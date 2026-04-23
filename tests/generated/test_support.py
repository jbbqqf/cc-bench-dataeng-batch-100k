"""Tests for the support transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.support import transform_support  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "support_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_support_dedupes_by_key():
    out = transform_support(_frame())
    assert len(out) == 2
    assert "support_id" in out.columns


def test_transform_support_adds_flag():
    out = transform_support(_frame())
    assert "is_high_duration_s" in out.columns
