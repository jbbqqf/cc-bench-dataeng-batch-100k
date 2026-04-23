"""Tests for the machine transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.machine import transform_machine  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "machine_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_machine_dedupes_by_key():
    out = transform_machine(_frame())
    assert len(out) == 2
    assert "machine_id" in out.columns


def test_transform_machine_adds_flag():
    out = transform_machine(_frame())
    assert "is_high_value" in out.columns
