"""Tests for the dinner transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.dinner import transform_dinner  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "dinner_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_dinner_dedupes_by_key():
    out = transform_dinner(_frame())
    assert len(out) == 2
    assert "dinner_id" in out.columns


def test_transform_dinner_adds_flag():
    out = transform_dinner(_frame())
    assert "is_high_quantity" in out.columns
