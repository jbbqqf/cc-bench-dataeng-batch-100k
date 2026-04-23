"""Tests for the oil transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.oil import transform_oil  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "oil_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_oil_dedupes_by_key():
    out = transform_oil(_frame())
    assert len(out) == 2
    assert "oil_id" in out.columns


def test_transform_oil_adds_flag():
    out = transform_oil(_frame())
    assert "is_high_amount" in out.columns
