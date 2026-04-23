"""Tests for the agent transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.agent import transform_agent  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "agent_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_agent_dedupes_by_key():
    out = transform_agent(_frame())
    assert len(out) == 2
    assert "agent_id" in out.columns


def test_transform_agent_adds_flag():
    out = transform_agent(_frame())
    assert "is_high_duration_s" in out.columns
