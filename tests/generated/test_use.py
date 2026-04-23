"""Tests for the use transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.use import transform_use  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "use_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_use_dedupes_by_key():
    out = transform_use(_frame())
    assert len(out) == 2
    assert "use_id" in out.columns


def test_transform_use_adds_flag():
    out = transform_use(_frame())
    assert "is_high_score" in out.columns
