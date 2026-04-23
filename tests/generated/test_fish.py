"""Tests for the fish transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.fish import transform_fish  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "fish_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_fish_dedupes_by_key():
    out = transform_fish(_frame())
    assert len(out) == 2
    assert "fish_id" in out.columns


def test_transform_fish_adds_flag():
    out = transform_fish(_frame())
    assert "is_high_amount" in out.columns
