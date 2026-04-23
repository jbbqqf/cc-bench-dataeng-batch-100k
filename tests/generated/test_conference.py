"""Tests for the conference transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.conference import transform_conference  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "conference_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_conference_dedupes_by_key():
    out = transform_conference(_frame())
    assert len(out) == 2
    assert "conference_id" in out.columns


def test_transform_conference_adds_flag():
    out = transform_conference(_frame())
    assert "is_high_score" in out.columns
