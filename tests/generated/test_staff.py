"""Tests for the staff transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.staff import transform_staff  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "staff_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_staff_dedupes_by_key():
    out = transform_staff(_frame())
    assert len(out) == 2
    assert "staff_id" in out.columns


def test_transform_staff_adds_flag():
    out = transform_staff(_frame())
    assert "is_high_amount" in out.columns
