"""Tests for the itself transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.itself import transform_itself  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "itself_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_itself_dedupes_by_key():
    out = transform_itself(_frame())
    assert len(out) == 2
    assert "itself_id" in out.columns


def test_transform_itself_adds_flag():
    out = transform_itself(_frame())
    assert "is_high_duration_s" in out.columns
