"""Tests for the prepare transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.prepare import transform_prepare  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "prepare_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_prepare_dedupes_by_key():
    out = transform_prepare(_frame())
    assert len(out) == 2
    assert "prepare_id" in out.columns


def test_transform_prepare_adds_flag():
    out = transform_prepare(_frame())
    assert "is_high_quantity" in out.columns
