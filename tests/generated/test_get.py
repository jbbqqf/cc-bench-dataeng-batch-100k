"""Tests for the get transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.get import transform_get  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "get_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_get_dedupes_by_key():
    out = transform_get(_frame())
    assert len(out) == 2
    assert "get_id" in out.columns


def test_transform_get_adds_flag():
    out = transform_get(_frame())
    assert "is_high_value" in out.columns
