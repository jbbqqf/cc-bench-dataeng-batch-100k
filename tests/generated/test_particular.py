"""Tests for the particular transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.particular import transform_particular  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "particular_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_particular_dedupes_by_key():
    out = transform_particular(_frame())
    assert len(out) == 2
    assert "particular_id" in out.columns


def test_transform_particular_adds_flag():
    out = transform_particular(_frame())
    assert "is_high_amount" in out.columns
