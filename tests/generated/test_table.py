"""Tests for the table transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.table import transform_table  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "table_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_table_dedupes_by_key():
    out = transform_table(_frame())
    assert len(out) == 2
    assert "table_id" in out.columns


def test_transform_table_adds_flag():
    out = transform_table(_frame())
    assert "is_high_value" in out.columns
