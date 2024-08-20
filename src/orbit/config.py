"""Central configuration for the Orbit batch data platform.

Everything env-driven is supposed to go through here. PLEASE add new settings to
``Settings`` instead of sprinkling ``os.environ[...]`` across the codebase -- we
got bitten twice last quarter by a stray ``GCP_PROJECT`` read that pointed prod
jobs at the staging dataset.   -- priya, 2024-11

Env vars honoured:
    ORBIT_ENV            staging | prod          (default: staging)
    ORBIT_GCP_PROJECT    GCP project id          (default: derived from ORBIT_ENV)
    ORBIT_REGION         GCP region              (default: europe-west1)
    ORBIT_DATA_BUCKET    override the data-lake bucket
"""
from __future__ import annotations

import os
from dataclasses import dataclass

DEFAULT_REGION = "europe-west1"

# project per environment. staging is the safe default so a forgotten env var
# never writes to prod.
_PROJECT_BY_ENV = {
    "staging": "orbit-data-staging",
    "prod": "orbit-data-prod",
}


def _env(name: str, default: str | None = None) -> str | None:
    v = os.environ.get(name)
    if v is None or v.strip() == "":
        return default
    return v.strip()


@dataclass(frozen=True)
class Settings:
    env: str
    project_id: str
    region: str
    # datasets
    raw_dataset: str
    staging_dataset: str
    marts_dataset: str
    feature_dataset: str
    # storage
    lake_bucket: str
    # misc
    max_bytes_billed: int

    @property
    def is_prod(self) -> bool:
        return self.env == "prod"

    def dataset(self, layer: str) -> str:
        """Fully-qualified dataset ref for a layer name (raw/staging/marts/feature)."""
        table = {
            "raw": self.raw_dataset,
            "staging": self.staging_dataset,
            "stg": self.staging_dataset,
            "marts": self.marts_dataset,
            "feature": self.feature_dataset,
        }[layer]
        return f"{self.project_id}.{table}"


def load_settings() -> Settings:
    env = (_env("ORBIT_ENV", "staging") or "staging").lower()
    if env not in _PROJECT_BY_ENV:
        raise ValueError(f"unknown ORBIT_ENV={env!r}, expected one of {list(_PROJECT_BY_ENV)}")
    project = _env("ORBIT_GCP_PROJECT", _PROJECT_BY_ENV[env])
    bucket = _env("ORBIT_DATA_BUCKET", f"orbit-data-lake-{env}")
    return Settings(
        env=env,
        project_id=project,
        region=_env("ORBIT_REGION", DEFAULT_REGION),
        raw_dataset="orbit_raw",
        staging_dataset="orbit_staging",
        marts_dataset="orbit_marts",
        feature_dataset="orbit_feature_store",
        lake_bucket=bucket,
        # 200 GiB scan ceiling; protects us from a runaway full-table scan
        max_bytes_billed=200 * 1024**3,
    )


# module-level singletons -- import these everywhere
settings = load_settings()
PROJECT_ID = settings.project_id
REGION = settings.region
