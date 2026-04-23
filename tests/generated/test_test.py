"""Tests for the test transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.test import transform_test  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "test_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_test_dedupes_by_key():
    out = transform_test(_frame())
    assert len(out) == 2
    assert "test_id" in out.columns


def test_transform_test_adds_flag():
    out = transform_test(_frame())
    assert "is_high_quantity" in out.columns
