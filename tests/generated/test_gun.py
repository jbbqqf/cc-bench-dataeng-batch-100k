"""Tests for the gun transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.gun import transform_gun  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "gun_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_gun_dedupes_by_key():
    out = transform_gun(_frame())
    assert len(out) == 2
    assert "gun_id" in out.columns


def test_transform_gun_adds_flag():
    out = transform_gun(_frame())
    assert "is_high_duration_s" in out.columns
