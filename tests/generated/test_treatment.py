"""Tests for the treatment transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.treatment import transform_treatment  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "treatment_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_treatment_dedupes_by_key():
    out = transform_treatment(_frame())
    assert len(out) == 2
    assert "treatment_id" in out.columns


def test_transform_treatment_adds_flag():
    out = transform_treatment(_frame())
    assert "is_high_value" in out.columns
