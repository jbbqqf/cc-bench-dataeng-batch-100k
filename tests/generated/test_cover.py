"""Tests for the cover transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.cover import transform_cover  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "cover_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_cover_dedupes_by_key():
    out = transform_cover(_frame())
    assert len(out) == 2
    assert "cover_id" in out.columns


def test_transform_cover_adds_flag():
    out = transform_cover(_frame())
    assert "is_high_value" in out.columns
