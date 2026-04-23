"""Tests for the three transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.three import transform_three  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "three_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_three_dedupes_by_key():
    out = transform_three(_frame())
    assert len(out) == 2
    assert "three_id" in out.columns


def test_transform_three_adds_flag():
    out = transform_three(_frame())
    assert "is_high_quantity" in out.columns
