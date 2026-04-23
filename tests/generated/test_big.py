"""Tests for the big transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.big import transform_big  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "big_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_big_dedupes_by_key():
    out = transform_big(_frame())
    assert len(out) == 2
    assert "big_id" in out.columns


def test_transform_big_adds_flag():
    out = transform_big(_frame())
    assert "is_high_value" in out.columns
