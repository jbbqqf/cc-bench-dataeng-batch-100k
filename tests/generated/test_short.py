"""Tests for the short transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.short import transform_short  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "short_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_short_dedupes_by_key():
    out = transform_short(_frame())
    assert len(out) == 2
    assert "short_id" in out.columns


def test_transform_short_adds_flag():
    out = transform_short(_frame())
    assert "is_high_duration_s" in out.columns
