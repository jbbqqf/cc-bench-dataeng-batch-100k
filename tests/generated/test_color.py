"""Tests for the color transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.color import transform_color  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "color_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_color_dedupes_by_key():
    out = transform_color(_frame())
    assert len(out) == 2
    assert "color_id" in out.columns


def test_transform_color_adds_flag():
    out = transform_color(_frame())
    assert "is_high_score" in out.columns
