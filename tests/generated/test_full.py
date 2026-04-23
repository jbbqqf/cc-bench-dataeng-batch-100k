"""Tests for the full transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.full import transform_full  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "full_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_full_dedupes_by_key():
    out = transform_full(_frame())
    assert len(out) == 2
    assert "full_id" in out.columns


def test_transform_full_adds_flag():
    out = transform_full(_frame())
    assert "is_high_value" in out.columns
