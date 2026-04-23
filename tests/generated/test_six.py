"""Tests for the six transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.six import transform_six  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "six_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_six_dedupes_by_key():
    out = transform_six(_frame())
    assert len(out) == 2
    assert "six_id" in out.columns


def test_transform_six_adds_flag():
    out = transform_six(_frame())
    assert "is_high_amount" in out.columns
