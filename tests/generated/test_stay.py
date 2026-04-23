"""Tests for the stay transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.stay import transform_stay  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "stay_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_stay_dedupes_by_key():
    out = transform_stay(_frame())
    assert len(out) == 2
    assert "stay_id" in out.columns


def test_transform_stay_adds_flag():
    out = transform_stay(_frame())
    assert "is_high_amount" in out.columns
