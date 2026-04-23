"""Tests for the first transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.first import transform_first  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "first_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_first_dedupes_by_key():
    out = transform_first(_frame())
    assert len(out) == 2
    assert "first_id" in out.columns


def test_transform_first_adds_flag():
    out = transform_first(_frame())
    assert "is_high_value" in out.columns
