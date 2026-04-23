"""Tests for the night transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.night import transform_night  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "night_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_night_dedupes_by_key():
    out = transform_night(_frame())
    assert len(out) == 2
    assert "night_id" in out.columns


def test_transform_night_adds_flag():
    out = transform_night(_frame())
    assert "is_high_value" in out.columns
