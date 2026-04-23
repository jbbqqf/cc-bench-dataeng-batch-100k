"""Tests for the opportunity transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.opportunity import transform_opportunity  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "opportunity_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_opportunity_dedupes_by_key():
    out = transform_opportunity(_frame())
    assert len(out) == 2
    assert "opportunity_id" in out.columns


def test_transform_opportunity_adds_flag():
    out = transform_opportunity(_frame())
    assert "is_high_duration_s" in out.columns
