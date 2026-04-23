"""Tests for the million transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.million import transform_million  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "million_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_million_dedupes_by_key():
    out = transform_million(_frame())
    assert len(out) == 2
    assert "million_id" in out.columns


def test_transform_million_adds_flag():
    out = transform_million(_frame())
    assert "is_high_amount" in out.columns
