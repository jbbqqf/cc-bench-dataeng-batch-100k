"""Tests for the others transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.others import transform_others  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "others_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_others_dedupes_by_key():
    out = transform_others(_frame())
    assert len(out) == 2
    assert "others_id" in out.columns


def test_transform_others_adds_flag():
    out = transform_others(_frame())
    assert "is_high_duration_s" in out.columns
