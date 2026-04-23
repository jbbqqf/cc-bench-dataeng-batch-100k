"""Tests for the control transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.control import transform_control  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "control_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_control_dedupes_by_key():
    out = transform_control(_frame())
    assert len(out) == 2
    assert "control_id" in out.columns


def test_transform_control_adds_flag():
    out = transform_control(_frame())
    assert "is_high_amount" in out.columns
