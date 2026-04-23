"""Tests for the rich transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.rich import transform_rich  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "rich_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_rich_dedupes_by_key():
    out = transform_rich(_frame())
    assert len(out) == 2
    assert "rich_id" in out.columns


def test_transform_rich_adds_flag():
    out = transform_rich(_frame())
    assert "is_high_quantity" in out.columns
