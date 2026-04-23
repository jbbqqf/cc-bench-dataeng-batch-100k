"""Tests for the want transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.want import transform_want  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "want_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_want_dedupes_by_key():
    out = transform_want(_frame())
    assert len(out) == 2
    assert "want_id" in out.columns


def test_transform_want_adds_flag():
    out = transform_want(_frame())
    assert "is_high_amount" in out.columns
