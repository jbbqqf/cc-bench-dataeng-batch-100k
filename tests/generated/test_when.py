"""Tests for the when transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.when import transform_when  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "when_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_when_dedupes_by_key():
    out = transform_when(_frame())
    assert len(out) == 2
    assert "when_id" in out.columns


def test_transform_when_adds_flag():
    out = transform_when(_frame())
    assert "is_high_quantity" in out.columns
