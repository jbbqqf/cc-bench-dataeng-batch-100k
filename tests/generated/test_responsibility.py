"""Tests for the responsibility transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.responsibility import transform_responsibility  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "responsibility_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_responsibility_dedupes_by_key():
    out = transform_responsibility(_frame())
    assert len(out) == 2
    assert "responsibility_id" in out.columns


def test_transform_responsibility_adds_flag():
    out = transform_responsibility(_frame())
    assert "is_high_score" in out.columns
