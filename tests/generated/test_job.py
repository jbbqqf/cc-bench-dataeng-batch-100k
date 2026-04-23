"""Tests for the job transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.job import transform_job  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "job_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_job_dedupes_by_key():
    out = transform_job(_frame())
    assert len(out) == 2
    assert "job_id" in out.columns


def test_transform_job_adds_flag():
    out = transform_job(_frame())
    assert "is_high_score" in out.columns
