"""Tests for the artist transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.artist import transform_artist  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "artist_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_artist_dedupes_by_key():
    out = transform_artist(_frame())
    assert len(out) == 2
    assert "artist_id" in out.columns


def test_transform_artist_adds_flag():
    out = transform_artist(_frame())
    assert "is_high_score" in out.columns
