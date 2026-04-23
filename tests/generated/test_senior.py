"""Tests for the senior transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.senior import transform_senior  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "senior_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_senior_dedupes_by_key():
    out = transform_senior(_frame())
    assert len(out) == 2
    assert "senior_id" in out.columns


def test_transform_senior_adds_flag():
    out = transform_senior(_frame())
    assert "is_high_amount" in out.columns
