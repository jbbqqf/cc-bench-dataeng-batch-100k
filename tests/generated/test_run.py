"""Tests for the run transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.run import transform_run  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "run_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_run_dedupes_by_key():
    out = transform_run(_frame())
    assert len(out) == 2
    assert "run_id" in out.columns


def test_transform_run_adds_flag():
    out = transform_run(_frame())
    assert "is_high_amount" in out.columns
