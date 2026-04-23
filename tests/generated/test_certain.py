"""Tests for the certain transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.certain import transform_certain  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "certain_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_certain_dedupes_by_key():
    out = transform_certain(_frame())
    assert len(out) == 2
    assert "certain_id" in out.columns


def test_transform_certain_adds_flag():
    out = transform_certain(_frame())
    assert "is_high_score" in out.columns
