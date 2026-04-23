"""Tests for the adult transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.adult import transform_adult  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "adult_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_adult_dedupes_by_key():
    out = transform_adult(_frame())
    assert len(out) == 2
    assert "adult_id" in out.columns


def test_transform_adult_adds_flag():
    out = transform_adult(_frame())
    assert "is_high_value" in out.columns
