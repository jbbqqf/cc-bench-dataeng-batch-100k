"""Tests for the dark transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.dark import transform_dark  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "dark_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_dark_dedupes_by_key():
    out = transform_dark(_frame())
    assert len(out) == 2
    assert "dark_id" in out.columns


def test_transform_dark_adds_flag():
    out = transform_dark(_frame())
    assert "is_high_amount" in out.columns
