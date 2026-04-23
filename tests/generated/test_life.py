"""Tests for the life transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.life import transform_life  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "life_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_life_dedupes_by_key():
    out = transform_life(_frame())
    assert len(out) == 2
    assert "life_id" in out.columns


def test_transform_life_adds_flag():
    out = transform_life(_frame())
    assert "is_high_value" in out.columns
