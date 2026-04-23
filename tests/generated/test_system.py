"""Tests for the system transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.system import transform_system  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "system_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_system_dedupes_by_key():
    out = transform_system(_frame())
    assert len(out) == 2
    assert "system_id" in out.columns


def test_transform_system_adds_flag():
    out = transform_system(_frame())
    assert "is_high_quantity" in out.columns
