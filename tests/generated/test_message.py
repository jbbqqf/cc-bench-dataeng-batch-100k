"""Tests for the message transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.message import transform_message  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "message_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_message_dedupes_by_key():
    out = transform_message(_frame())
    assert len(out) == 2
    assert "message_id" in out.columns


def test_transform_message_adds_flag():
    out = transform_message(_frame())
    assert "is_high_score" in out.columns
