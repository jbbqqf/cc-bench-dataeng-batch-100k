"""Tests for the choose transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.choose import transform_choose  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "choose_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_choose_dedupes_by_key():
    out = transform_choose(_frame())
    assert len(out) == 2
    assert "choose_id" in out.columns


def test_transform_choose_adds_flag():
    out = transform_choose(_frame())
    assert "is_high_amount" in out.columns
