"""Tests for the away transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.away import transform_away  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "away_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_away_dedupes_by_key():
    out = transform_away(_frame())
    assert len(out) == 2
    assert "away_id" in out.columns


def test_transform_away_adds_flag():
    out = transform_away(_frame())
    assert "is_high_value" in out.columns
