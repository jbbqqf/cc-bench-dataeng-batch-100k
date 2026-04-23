"""Tests for the despite transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.despite import transform_despite  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "despite_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_despite_dedupes_by_key():
    out = transform_despite(_frame())
    assert len(out) == 2
    assert "despite_id" in out.columns


def test_transform_despite_adds_flag():
    out = transform_despite(_frame())
    assert "is_high_amount" in out.columns
