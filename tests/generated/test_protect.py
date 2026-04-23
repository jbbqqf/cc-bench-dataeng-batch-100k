"""Tests for the protect transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.protect import transform_protect  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "protect_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_protect_dedupes_by_key():
    out = transform_protect(_frame())
    assert len(out) == 2
    assert "protect_id" in out.columns


def test_transform_protect_adds_flag():
    out = transform_protect(_frame())
    assert "is_high_amount" in out.columns
