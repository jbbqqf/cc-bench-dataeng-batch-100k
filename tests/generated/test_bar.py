"""Tests for the bar transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.bar import transform_bar  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "bar_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_bar_dedupes_by_key():
    out = transform_bar(_frame())
    assert len(out) == 2
    assert "bar_id" in out.columns


def test_transform_bar_adds_flag():
    out = transform_bar(_frame())
    assert "is_high_amount" in out.columns
