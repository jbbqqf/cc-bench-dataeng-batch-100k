"""Tests for the should transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.should import transform_should  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "should_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_should_dedupes_by_key():
    out = transform_should(_frame())
    assert len(out) == 2
    assert "should_id" in out.columns


def test_transform_should_adds_flag():
    out = transform_should(_frame())
    assert "is_high_value" in out.columns
