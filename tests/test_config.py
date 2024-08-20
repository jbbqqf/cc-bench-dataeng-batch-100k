"""Tests for orbit.config env handling.

We exercise ``load_settings()`` rather than the module-level ``settings``
singleton, since that one is frozen at first import. ``load_settings`` re-reads
the environment on every call, which is exactly what we want to poke at.
"""
from __future__ import annotations

import pytest

from orbit import config


def _clear_orbit_env(monkeypatch):
    for var in ("ORBIT_ENV", "ORBIT_GCP_PROJECT", "ORBIT_REGION", "ORBIT_DATA_BUCKET"):
        monkeypatch.delenv(var, raising=False)


def test_default_env_is_staging(monkeypatch):
    _clear_orbit_env(monkeypatch)
    s = config.load_settings()
    assert s.env == "staging"
    assert s.project_id == "orbit-data-staging"
    assert s.is_prod is False
    assert s.region == "europe-west1"
    assert s.lake_bucket == "orbit-data-lake-staging"


def test_prod_env(monkeypatch):
    _clear_orbit_env(monkeypatch)
    monkeypatch.setenv("ORBIT_ENV", "prod")
    s = config.load_settings()
    assert s.env == "prod"
    assert s.project_id == "orbit-data-prod"
    assert s.is_prod is True
    assert s.lake_bucket == "orbit-data-lake-prod"


def test_env_is_case_insensitive(monkeypatch):
    _clear_orbit_env(monkeypatch)
    monkeypatch.setenv("ORBIT_ENV", "PROD")
    s = config.load_settings()
    assert s.env == "prod"
    assert s.project_id == "orbit-data-prod"


def test_unknown_env_raises(monkeypatch):
    _clear_orbit_env(monkeypatch)
    monkeypatch.setenv("ORBIT_ENV", "qa")
    with pytest.raises(ValueError):
        config.load_settings()


def test_project_override_wins(monkeypatch):
    _clear_orbit_env(monkeypatch)
    monkeypatch.setenv("ORBIT_ENV", "staging")
    monkeypatch.setenv("ORBIT_GCP_PROJECT", "my-sandbox-123")
    s = config.load_settings()
    # explicit project beats the env-derived default
    assert s.project_id == "my-sandbox-123"
    # env label is untouched by the project override
    assert s.env == "staging"


def test_blank_env_var_falls_back_to_default(monkeypatch):
    _clear_orbit_env(monkeypatch)
    # whitespace-only is treated as unset by the _env helper
    monkeypatch.setenv("ORBIT_REGION", "   ")
    s = config.load_settings()
    assert s.region == config.DEFAULT_REGION


def test_dataset_layer_lookup(monkeypatch):
    _clear_orbit_env(monkeypatch)
    s = config.load_settings()
    assert s.dataset("raw") == "orbit-data-staging.orbit_raw"
    assert s.dataset("staging") == "orbit-data-staging.orbit_staging"
    # 'stg' is an accepted alias for staging
    assert s.dataset("stg") == s.dataset("staging")
    assert s.dataset("marts") == "orbit-data-staging.orbit_marts"
    assert s.dataset("feature") == "orbit-data-staging.orbit_feature_store"
