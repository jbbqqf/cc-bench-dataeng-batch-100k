"""Tests for the let transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.let import transform_let  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "let_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_let_dedupes_by_key():
    out = transform_let(_frame())
    assert len(out) == 2
    assert "let_id" in out.columns


def test_transform_let_adds_flag():
    out = transform_let(_frame())
    assert "is_high_amount" in out.columns
