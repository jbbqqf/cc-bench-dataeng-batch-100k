"""Tests for the foot transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.foot import transform_foot  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "foot_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_foot_dedupes_by_key():
    out = transform_foot(_frame())
    assert len(out) == 2
    assert "foot_id" in out.columns


def test_transform_foot_adds_flag():
    out = transform_foot(_frame())
    assert "is_high_value" in out.columns
