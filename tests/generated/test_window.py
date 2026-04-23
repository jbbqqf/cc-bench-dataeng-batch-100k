"""Tests for the window transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.window import transform_window  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "window_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_window_dedupes_by_key():
    out = transform_window(_frame())
    assert len(out) == 2
    assert "window_id" in out.columns


def test_transform_window_adds_flag():
    out = transform_window(_frame())
    assert "is_high_quantity" in out.columns
