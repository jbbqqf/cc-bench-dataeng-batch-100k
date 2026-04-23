"""Tests for the ten transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.ten import transform_ten  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "ten_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_ten_dedupes_by_key():
    out = transform_ten(_frame())
    assert len(out) == 2
    assert "ten_id" in out.columns


def test_transform_ten_adds_flag():
    out = transform_ten(_frame())
    assert "is_high_quantity" in out.columns
