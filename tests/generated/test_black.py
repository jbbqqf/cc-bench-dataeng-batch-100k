"""Tests for the black transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.black import transform_black  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "black_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_black_dedupes_by_key():
    out = transform_black(_frame())
    assert len(out) == 2
    assert "black_id" in out.columns


def test_transform_black_adds_flag():
    out = transform_black(_frame())
    assert "is_high_quantity" in out.columns
