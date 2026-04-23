"""Tests for the american transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.american import transform_american  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "american_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_american_dedupes_by_key():
    out = transform_american(_frame())
    assert len(out) == 2
    assert "american_id" in out.columns


def test_transform_american_adds_flag():
    out = transform_american(_frame())
    assert "is_high_amount" in out.columns
