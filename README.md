# Orbit — batch data platform

Retail analytics batch platform. Ingests raw event + transactional data into
BigQuery, cleans/conforms it (staging), builds the analytics marts, and
maintains a small **feature store** that the ranking + churn models read from.

```
            ┌──────────────┐     ┌───────────────┐     ┌────────────┐
 GCS / Pub  │   raw_*      │ →   │  staging_*    │ →   │  marts_*   │ → BI / exports
  landing   │ (BQ + Beam)  │     │ (pandas/Spark)│     │ (Dataform) │
            └──────────────┘     └───────┬───────┘     └────────────┘
                                         │
                                  ┌──────▼───────┐
                                  │ feature_store│ → Vertex / online serving
                                  └──────────────┘
```

## Layout

| Path | What |
|---|---|
| `src/orbit/` | the Python package — config, BQ/GCS IO, pandas transforms, PySpark jobs, pipeline glue |
| `sql/` | hand-written BigQuery SQL (raw → staging) |
| `dataform/` | Dataform project: staging + marts models (`.sqlx`) |
| `beam/` | Apache Beam (Java) — the high-throughput event enrichment job, runs on Dataflow |
| `dags/` | Cloud Composer / Airflow DAGs that schedule everything |
| `workflows/` | Cloud Workflows YAML (lighter orchestration for the hourly path) |
| `functions/` | Cloud Functions (event-triggered ingest kick-offs) |
| `cloudrun/` | the Cloud Run **job** that runs the daily batch container |
| `terraform/` | infra: BQ datasets, GCS, Dataproc, Composer, IAM |
| `docker/` | images for the batch + spark jobs |
| `scripts/` | local-run + deploy + backfill helpers (bash) |
| `tests/` | pytest |

## Config

All configuration is environment-driven through `orbit.config`. Set `ORBIT_ENV`
(`staging` / `prod`); everything else derives from it. **Do not** read
`os.environ` directly elsewhere — import `from orbit.config import settings`.

```python
from orbit.config import settings
client.query(f"select * from {settings.dataset('staging')}.orders")
```

## Feature store

`feature_store` is just a set of BigQuery tables under the `orbit_feature_store`
dataset, refreshed by the `feature_*` transforms in the daily DAG. Online serving
reads the latest snapshot. **Staleness note:** the snapshot is keyed by
`feature_date`, and the daily DAG backfills it from the *previous* close — if the
upstream `staging_*` tables land late, the feature snapshot silently reuses
yesterday's values (see `transforms/features.py`).

## Running locally

```bash
make install
ORBIT_ENV=staging ./scripts/run_local.sh daily_batch --date 2026-05-01
make test
```

## Deploy

CI builds the container, pushes to Artifact Registry, and updates the Cloud Run
job + Composer DAGs. See `.github/workflows/deploy.yml`. Infra changes go through
`terraform apply` (manually, for now — TODO automate).
