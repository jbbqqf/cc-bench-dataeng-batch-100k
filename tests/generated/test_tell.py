"""Tests for the tell transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.tell import transform_tell  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "tell_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_tell_dedupes_by_key():
    out = transform_tell(_frame())
    assert len(out) == 2
    assert "tell_id" in out.columns


def test_transform_tell_adds_flag():
    out = transform_tell(_frame())
    assert "is_high_score" in out.columns
