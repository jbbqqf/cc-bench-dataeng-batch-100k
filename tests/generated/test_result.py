"""Tests for the result transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.result import transform_result  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "result_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_result_dedupes_by_key():
    out = transform_result(_frame())
    assert len(out) == 2
    assert "result_id" in out.columns


def test_transform_result_adds_flag():
    out = transform_result(_frame())
    assert "is_high_quantity" in out.columns
