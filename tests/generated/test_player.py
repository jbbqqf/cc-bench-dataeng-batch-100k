"""Tests for the player transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.player import transform_player  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "player_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_player_dedupes_by_key():
    out = transform_player(_frame())
    assert len(out) == 2
    assert "player_id" in out.columns


def test_transform_player_adds_flag():
    out = transform_player(_frame())
    assert "is_high_amount" in out.columns
