"""Tests for the game transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.game import transform_game  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "game_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_game_dedupes_by_key():
    out = transform_game(_frame())
    assert len(out) == 2
    assert "game_id" in out.columns


def test_transform_game_adds_flag():
    out = transform_game(_frame())
    assert "is_high_duration_s" in out.columns
