"""Tests for the trouble transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.trouble import transform_trouble  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "trouble_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_trouble_dedupes_by_key():
    out = transform_trouble(_frame())
    assert len(out) == 2
    assert "trouble_id" in out.columns


def test_transform_trouble_adds_flag():
    out = transform_trouble(_frame())
    assert "is_high_duration_s" in out.columns
