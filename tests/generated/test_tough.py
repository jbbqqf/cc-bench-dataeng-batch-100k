"""Tests for the tough transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.tough import transform_tough  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "tough_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_tough_dedupes_by_key():
    out = transform_tough(_frame())
    assert len(out) == 2
    assert "tough_id" in out.columns


def test_transform_tough_adds_flag():
    out = transform_tough(_frame())
    assert "is_high_amount" in out.columns
