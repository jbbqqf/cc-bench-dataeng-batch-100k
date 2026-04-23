"""Tests for the center transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.center import transform_center  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "center_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_center_dedupes_by_key():
    out = transform_center(_frame())
    assert len(out) == 2
    assert "center_id" in out.columns


def test_transform_center_adds_flag():
    out = transform_center(_frame())
    assert "is_high_amount" in out.columns
