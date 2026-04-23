"""Tests for the focus transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.focus import transform_focus  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "focus_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_focus_dedupes_by_key():
    out = transform_focus(_frame())
    assert len(out) == 2
    assert "focus_id" in out.columns


def test_transform_focus_adds_flag():
    out = transform_focus(_frame())
    assert "is_high_quantity" in out.columns
