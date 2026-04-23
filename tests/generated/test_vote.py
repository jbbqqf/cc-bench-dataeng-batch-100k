"""Tests for the vote transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.vote import transform_vote  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "vote_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_vote_dedupes_by_key():
    out = transform_vote(_frame())
    assert len(out) == 2
    assert "vote_id" in out.columns


def test_transform_vote_adds_flag():
    out = transform_vote(_frame())
    assert "is_high_value" in out.columns
