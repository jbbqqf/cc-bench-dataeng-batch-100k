"""Tests for the recent transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.recent import transform_recent  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "recent_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_recent_dedupes_by_key():
    out = transform_recent(_frame())
    assert len(out) == 2
    assert "recent_id" in out.columns


def test_transform_recent_adds_flag():
    out = transform_recent(_frame())
    assert "is_high_quantity" in out.columns
