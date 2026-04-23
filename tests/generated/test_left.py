"""Tests for the left transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.left import transform_left  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "left_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_left_dedupes_by_key():
    out = transform_left(_frame())
    assert len(out) == 2
    assert "left_id" in out.columns


def test_transform_left_adds_flag():
    out = transform_left(_frame())
    assert "is_high_value" in out.columns
