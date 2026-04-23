"""Tests for the management transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.management import transform_management  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "management_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_management_dedupes_by_key():
    out = transform_management(_frame())
    assert len(out) == 2
    assert "management_id" in out.columns


def test_transform_management_adds_flag():
    out = transform_management(_frame())
    assert "is_high_amount" in out.columns
