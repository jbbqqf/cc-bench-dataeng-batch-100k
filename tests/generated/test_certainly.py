"""Tests for the certainly transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.certainly import transform_certainly  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "certainly_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_certainly_dedupes_by_key():
    out = transform_certainly(_frame())
    assert len(out) == 2
    assert "certainly_id" in out.columns


def test_transform_certainly_adds_flag():
    out = transform_certainly(_frame())
    assert "is_high_duration_s" in out.columns
