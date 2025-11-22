# Cloud Run job image for the orbit batch pipelines.
# Built by CI and pushed to europe-west1-docker.pkg.dev/orbit-data-<env>/orbit/job.
#
# Slim base; pyspark pulls a JRE in but the heavy Spark jobs run on Dataproc, not
# here -- this image only needs the local pandas path + the CLI.  -- ops
FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    ORBIT_ENV=staging

WORKDIR /app

# install deps first so the layer caches across code-only changes
COPY requirements.txt ./
RUN pip install --upgrade pip && pip install -r requirements.txt

# the orbit package + this entrypoint
COPY src/ ./src/
COPY cloudrun/job_entrypoint.py ./job_entrypoint.py

# make the orbit package importable without a full editable install
ENV PYTHONPATH=/app/src

# default to yesterday's daily-batch; overridden per-execution by the workflow's
# containerOverrides.args (["daily-batch","--date","..."] etc).
ENTRYPOINT ["python", "job_entrypoint.py"]
