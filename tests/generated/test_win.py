"""Tests for the win transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.win import transform_win  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "win_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_win_dedupes_by_key():
    out = transform_win(_frame())
    assert len(out) == 2
    assert "win_id" in out.columns


def test_transform_win_adds_flag():
    out = transform_win(_frame())
    assert "is_high_value" in out.columns
