"""Tests for the do transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.do import transform_do  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "do_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_do_dedupes_by_key():
    out = transform_do(_frame())
    assert len(out) == 2
    assert "do_id" in out.columns


def test_transform_do_adds_flag():
    out = transform_do(_frame())
    assert "is_high_quantity" in out.columns
