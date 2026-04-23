"""Tests for the role transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.role import transform_role  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "role_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_role_dedupes_by_key():
    out = transform_role(_frame())
    assert len(out) == 2
    assert "role_id" in out.columns


def test_transform_role_adds_flag():
    out = transform_role(_frame())
    assert "is_high_amount" in out.columns
