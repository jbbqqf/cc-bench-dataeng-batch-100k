"""Tests for the keep transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.keep import transform_keep  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "keep_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_keep_dedupes_by_key():
    out = transform_keep(_frame())
    assert len(out) == 2
    assert "keep_id" in out.columns


def test_transform_keep_adds_flag():
    out = transform_keep(_frame())
    assert "is_high_amount" in out.columns
