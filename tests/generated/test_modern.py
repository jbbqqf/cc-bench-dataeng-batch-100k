"""Tests for the modern transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.modern import transform_modern  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "modern_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_modern_dedupes_by_key():
    out = transform_modern(_frame())
    assert len(out) == 2
    assert "modern_id" in out.columns


def test_transform_modern_adds_flag():
    out = transform_modern(_frame())
    assert "is_high_value" in out.columns
