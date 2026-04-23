"""Tests for the realize transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.realize import transform_realize  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "realize_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_realize_dedupes_by_key():
    out = transform_realize(_frame())
    assert len(out) == 2
    assert "realize_id" in out.columns


def test_transform_realize_adds_flag():
    out = transform_realize(_frame())
    assert "is_high_quantity" in out.columns
