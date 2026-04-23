"""Tests for the check transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.check import transform_check  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "check_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_check_dedupes_by_key():
    out = transform_check(_frame())
    assert len(out) == 2
    assert "check_id" in out.columns


def test_transform_check_adds_flag():
    out = transform_check(_frame())
    assert "is_high_duration_s" in out.columns
