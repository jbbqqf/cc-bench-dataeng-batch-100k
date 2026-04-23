"""Tests for the look transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.look import transform_look  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "look_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_look_dedupes_by_key():
    out = transform_look(_frame())
    assert len(out) == 2
    assert "look_id" in out.columns


def test_transform_look_adds_flag():
    out = transform_look(_frame())
    assert "is_high_amount" in out.columns
