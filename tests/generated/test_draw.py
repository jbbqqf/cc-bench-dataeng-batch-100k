"""Tests for the draw transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.draw import transform_draw  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "draw_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_draw_dedupes_by_key():
    out = transform_draw(_frame())
    assert len(out) == 2
    assert "draw_id" in out.columns


def test_transform_draw_adds_flag():
    out = transform_draw(_frame())
    assert "is_high_value" in out.columns
