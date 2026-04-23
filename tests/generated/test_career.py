"""Tests for the career transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.career import transform_career  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "career_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_career_dedupes_by_key():
    out = transform_career(_frame())
    assert len(out) == 2
    assert "career_id" in out.columns


def test_transform_career_adds_flag():
    out = transform_career(_frame())
    assert "is_high_quantity" in out.columns
