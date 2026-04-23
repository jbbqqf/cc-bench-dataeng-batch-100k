"""Tests for the meeting transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.meeting import transform_meeting  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "meeting_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_meeting_dedupes_by_key():
    out = transform_meeting(_frame())
    assert len(out) == 2
    assert "meeting_id" in out.columns


def test_transform_meeting_adds_flag():
    out = transform_meeting(_frame())
    assert "is_high_quantity" in out.columns
