"""Tests for the fine transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.fine import transform_fine  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "fine_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_fine_dedupes_by_key():
    out = transform_fine(_frame())
    assert len(out) == 2
    assert "fine_id" in out.columns


def test_transform_fine_adds_flag():
    out = transform_fine(_frame())
    assert "is_high_value" in out.columns
