"""Tests for the employee transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.employee import transform_employee  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "employee_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_employee_dedupes_by_key():
    out = transform_employee(_frame())
    assert len(out) == 2
    assert "employee_id" in out.columns


def test_transform_employee_adds_flag():
    out = transform_employee(_frame())
    assert "is_high_quantity" in out.columns
