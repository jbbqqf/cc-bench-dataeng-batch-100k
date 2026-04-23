"""Tests for the person transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.person import transform_person  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "person_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_person_dedupes_by_key():
    out = transform_person(_frame())
    assert len(out) == 2
    assert "person_id" in out.columns


def test_transform_person_adds_flag():
    out = transform_person(_frame())
    assert "is_high_amount" in out.columns
