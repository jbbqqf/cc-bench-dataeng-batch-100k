"""Tests for the including transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.including import transform_including  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "including_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_including_dedupes_by_key():
    out = transform_including(_frame())
    assert len(out) == 2
    assert "including_id" in out.columns


def test_transform_including_adds_flag():
    out = transform_including(_frame())
    assert "is_high_quantity" in out.columns
