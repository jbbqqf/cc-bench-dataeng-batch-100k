"""Tests for the reality transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.reality import transform_reality  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "reality_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_reality_dedupes_by_key():
    out = transform_reality(_frame())
    assert len(out) == 2
    assert "reality_id" in out.columns


def test_transform_reality_adds_flag():
    out = transform_reality(_frame())
    assert "is_high_amount" in out.columns
