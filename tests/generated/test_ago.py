"""Tests for the ago transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.ago import transform_ago  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "ago_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_ago_dedupes_by_key():
    out = transform_ago(_frame())
    assert len(out) == 2
    assert "ago_id" in out.columns


def test_transform_ago_adds_flag():
    out = transform_ago(_frame())
    assert "is_high_amount" in out.columns
