"""Tests for the leader transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.leader import transform_leader  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "leader_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_leader_dedupes_by_key():
    out = transform_leader(_frame())
    assert len(out) == 2
    assert "leader_id" in out.columns


def test_transform_leader_adds_flag():
    out = transform_leader(_frame())
    assert "is_high_score" in out.columns
