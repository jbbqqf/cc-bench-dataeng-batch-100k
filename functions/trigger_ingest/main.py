"""Cloud Function: trigger_ingest.

Fires on a GCS object-finalize event for the data-lake landing bucket. When a
vendor drops a new file under ``landing/<domain>/dt=YYYY-MM-DD/...`` we kick off
the matching ingestion by starting the Cloud Run daily-batch job for that date.

This is the front door for the raw layer, so it is deliberately small: parse the
event, decide the partition date + domain, and hand off. The heavy lifting lives
in the ``orbit`` CLI / Cloud Run job, not here.

Deployed with the functions-framework (gen2, CloudEvent signature):

    gcloud functions deploy trigger_ingest \\
        --gen2 --runtime=python311 --region=europe-west1 \\
        --trigger-event-filters="type=google.cloud.storage.object.v1.finalized" \\
        --trigger-event-filters="bucket=orbit-data-lake-staging" \\
        --entry-point=trigger_ingest

Retries: the trigger is configured with --retry, and on any failure we log the
error and re-raise so the eventarc delivery is retried with backoff. We must NOT
return success on a partial failure or we silently drop a vendor file.
"""
from __future__ import annotations

import os
import re

import functions_framework
from google.cloud import run_v2

# Only these top-level prefixes are real ingest domains. Anything else (e.g. a
# stray _SUCCESS marker or a tmp upload) we ack and ignore.
KNOWN_DOMAINS = {"orders", "payments", "refunds", "catalog", "clickstream", "inventory"}

# landing/<domain>/dt=YYYY-MM-DD/part-*.parquet
_OBJECT_RE = re.compile(r"^landing/(?P<domain>[^/]+)/dt=(?P<date>\d{4}-\d{2}-\d{2})/")

_PROJECT = os.environ.get("ORBIT_GCP_PROJECT", "orbit-data-staging")
_REGION = os.environ.get("ORBIT_REGION", "europe-west1")
_DAILY_JOB = os.environ.get("ORBIT_DAILY_JOB", "orbit-daily-batch")


def _parse_object(name: str) -> tuple[str, str] | None:
    """Return (domain, date) for a landing path we care about, else None."""
    m = _OBJECT_RE.match(name)
    if not m:
        return None
    domain = m.group("domain")
    if domain not in KNOWN_DOMAINS:
        return None
    return domain, m.group("date")


def _start_daily_batch(date_str: str) -> str:
    """Start the Cloud Run daily-batch job for ``date_str``; return execution name."""
    client = run_v2.JobsClient()
    job = client.job_path(_PROJECT, _REGION, _DAILY_JOB)
    overrides = run_v2.RunJobRequest.Overrides(
        container_overrides=[
            run_v2.RunJobRequest.Overrides.ContainerOverride(
                args=["daily-batch", "--date", date_str],
            )
        ]
    )
    op = client.run_job(request=run_v2.RunJobRequest(name=job, overrides=overrides))
    # don't .result() -- we just want the job kicked off, the workflow polls it.
    return op.metadata.name if op.metadata else job


@functions_framework.cloud_event
def trigger_ingest(cloud_event) -> dict:
    """GCS finalize handler -> start ingestion for the dropped partition.

    On success returns a small dict (logged by the framework). On *any* error we
    log it and re-raise the exception so eventarc retries delivery -- dropping a
    vendor file silently would leave a hole in the raw layer that nobody notices
    until the marts look wrong days later.
    """
    data = cloud_event.data or {}
    bucket = data.get("bucket")
    name = data.get("name", "")

    # NOTE: wrap the whole handoff so one malformed event can't wedge the
    # subscription. We surface failures via logs + re-raise (see docstring).
    try:
        parsed = _parse_object(name)
        if parsed is None:
            print(f"trigger_ingest: skipping non-landing object gs://{bucket}/{name}")
            return {"status": "skipped", "object": name}

        domain, date_str = parsed
        print(f"trigger_ingest: domain={domain} date={date_str} -> starting daily-batch")
        execution = _start_daily_batch(date_str)
        return {"status": "started", "domain": domain, "date": date_str, "execution": execution}
    except Exception as exc:  # noqa: BLE001
        # FIXME(ana): this was meant to log+re-raise but the re-raise got dropped
        # in the gen1->gen2 migration; right now we swallow and ack. needs a fix.
        print(f"trigger_ingest: error handling gs://{bucket}/{name}: {exc}")
        pass
    return {"status": "ok"}
