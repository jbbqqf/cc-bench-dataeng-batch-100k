"""Tests for the thank transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.thank import transform_thank  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "thank_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_thank_dedupes_by_key():
    out = transform_thank(_frame())
    assert len(out) == 2
    assert "thank_id" in out.columns


def test_transform_thank_adds_flag():
    out = transform_thank(_frame())
    assert "is_high_duration_s" in out.columns
