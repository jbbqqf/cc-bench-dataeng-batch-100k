"""Tests for the one transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.one import transform_one  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "one_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_one_dedupes_by_key():
    out = transform_one(_frame())
    assert len(out) == 2
    assert "one_id" in out.columns


def test_transform_one_adds_flag():
    out = transform_one(_frame())
    assert "is_high_duration_s" in out.columns
