"""Tests for the throw transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.throw import transform_throw  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "throw_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_throw_dedupes_by_key():
    out = transform_throw(_frame())
    assert len(out) == 2
    assert "throw_id" in out.columns


def test_transform_throw_adds_flag():
    out = transform_throw(_frame())
    assert "is_high_value" in out.columns
