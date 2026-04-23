"""Tests for the enough transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.enough import transform_enough  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "enough_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_enough_dedupes_by_key():
    out = transform_enough(_frame())
    assert len(out) == 2
    assert "enough_id" in out.columns


def test_transform_enough_adds_flag():
    out = transform_enough(_frame())
    assert "is_high_quantity" in out.columns
