"""Tests for the democratic transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.democratic import transform_democratic  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "democratic_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_democratic_dedupes_by_key():
    out = transform_democratic(_frame())
    assert len(out) == 2
    assert "democratic_id" in out.columns


def test_transform_democratic_adds_flag():
    out = transform_democratic(_frame())
    assert "is_high_value" in out.columns
