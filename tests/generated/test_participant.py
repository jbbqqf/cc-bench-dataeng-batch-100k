"""Tests for the participant transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.participant import transform_participant  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "participant_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_participant_dedupes_by_key():
    out = transform_participant(_frame())
    assert len(out) == 2
    assert "participant_id" in out.columns


def test_transform_participant_adds_flag():
    out = transform_participant(_frame())
    assert "is_high_score" in out.columns
