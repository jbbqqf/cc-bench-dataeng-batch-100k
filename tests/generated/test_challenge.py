"""Tests for the challenge transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.challenge import transform_challenge  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "challenge_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_challenge_dedupes_by_key():
    out = transform_challenge(_frame())
    assert len(out) == 2
    assert "challenge_id" in out.columns


def test_transform_challenge_adds_flag():
    out = transform_challenge(_frame())
    assert "is_high_score" in out.columns
