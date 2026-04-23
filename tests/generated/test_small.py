"""Tests for the small transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.small import transform_small  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "small_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_small_dedupes_by_key():
    out = transform_small(_frame())
    assert len(out) == 2
    assert "small_id" in out.columns


def test_transform_small_adds_flag():
    out = transform_small(_frame())
    assert "is_high_value" in out.columns
