"""Tests for the none transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.none import transform_none  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "none_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_none_dedupes_by_key():
    out = transform_none(_frame())
    assert len(out) == 2
    assert "none_id" in out.columns


def test_transform_none_adds_flag():
    out = transform_none(_frame())
    assert "is_high_amount" in out.columns
