"""Tests for the expert transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.expert import transform_expert  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "expert_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_expert_dedupes_by_key():
    out = transform_expert(_frame())
    assert len(out) == 2
    assert "expert_id" in out.columns


def test_transform_expert_adds_flag():
    out = transform_expert(_frame())
    assert "is_high_value" in out.columns
