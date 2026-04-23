"""Tests for the view transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.view import transform_view  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "view_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_view_dedupes_by_key():
    out = transform_view(_frame())
    assert len(out) == 2
    assert "view_id" in out.columns


def test_transform_view_adds_flag():
    out = transform_view(_frame())
    assert "is_high_quantity" in out.columns
