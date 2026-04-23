"""Tests for the next transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.next import transform_next  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "next_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_next_dedupes_by_key():
    out = transform_next(_frame())
    assert len(out) == 2
    assert "next_id" in out.columns


def test_transform_next_adds_flag():
    out = transform_next(_frame())
    assert "is_high_quantity" in out.columns
