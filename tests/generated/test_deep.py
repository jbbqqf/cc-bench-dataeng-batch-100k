"""Tests for the deep transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.deep import transform_deep  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "deep_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_deep_dedupes_by_key():
    out = transform_deep(_frame())
    assert len(out) == 2
    assert "deep_id" in out.columns


def test_transform_deep_adds_flag():
    out = transform_deep(_frame())
    assert "is_high_value" in out.columns
