"""Tests for the improve transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.improve import transform_improve  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "improve_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_improve_dedupes_by_key():
    out = transform_improve(_frame())
    assert len(out) == 2
    assert "improve_id" in out.columns


def test_transform_improve_adds_flag():
    out = transform_improve(_frame())
    assert "is_high_value" in out.columns
