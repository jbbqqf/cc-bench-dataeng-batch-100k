"""Tests for the rest transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.rest import transform_rest  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "rest_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_rest_dedupes_by_key():
    out = transform_rest(_frame())
    assert len(out) == 2
    assert "rest_id" in out.columns


def test_transform_rest_adds_flag():
    out = transform_rest(_frame())
    assert "is_high_amount" in out.columns
