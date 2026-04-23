"""Tests for the home transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.home import transform_home  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "home_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_home_dedupes_by_key():
    out = transform_home(_frame())
    assert len(out) == 2
    assert "home_id" in out.columns


def test_transform_home_adds_flag():
    out = transform_home(_frame())
    assert "is_high_duration_s" in out.columns
