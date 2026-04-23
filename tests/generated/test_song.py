"""Tests for the song transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.song import transform_song  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "song_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_song_dedupes_by_key():
    out = transform_song(_frame())
    assert len(out) == 2
    assert "song_id" in out.columns


def test_transform_song_adds_flag():
    out = transform_song(_frame())
    assert "is_high_amount" in out.columns
