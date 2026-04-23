"""Tests for the tonight transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.tonight import transform_tonight  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "tonight_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_tonight_dedupes_by_key():
    out = transform_tonight(_frame())
    assert len(out) == 2
    assert "tonight_id" in out.columns


def test_transform_tonight_adds_flag():
    out = transform_tonight(_frame())
    assert "is_high_duration_s" in out.columns
