"""Tests for the voice transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.voice import transform_voice  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "voice_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_voice_dedupes_by_key():
    out = transform_voice(_frame())
    assert len(out) == 2
    assert "voice_id" in out.columns


def test_transform_voice_adds_flag():
    out = transform_voice(_frame())
    assert "is_high_score" in out.columns
