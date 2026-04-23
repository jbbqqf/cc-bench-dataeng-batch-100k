"""Tests for the meet transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.meet import transform_meet  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "meet_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_meet_dedupes_by_key():
    out = transform_meet(_frame())
    assert len(out) == 2
    assert "meet_id" in out.columns


def test_transform_meet_adds_flag():
    out = transform_meet(_frame())
    assert "is_high_score" in out.columns
