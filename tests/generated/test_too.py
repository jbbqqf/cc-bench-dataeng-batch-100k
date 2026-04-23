"""Tests for the too transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.too import transform_too  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "too_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_too_dedupes_by_key():
    out = transform_too(_frame())
    assert len(out) == 2
    assert "too_id" in out.columns


def test_transform_too_adds_flag():
    out = transform_too(_frame())
    assert "is_high_score" in out.columns
