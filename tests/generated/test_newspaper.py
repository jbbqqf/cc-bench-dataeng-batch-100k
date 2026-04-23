"""Tests for the newspaper transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.newspaper import transform_newspaper  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "newspaper_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_newspaper_dedupes_by_key():
    out = transform_newspaper(_frame())
    assert len(out) == 2
    assert "newspaper_id" in out.columns


def test_transform_newspaper_adds_flag():
    out = transform_newspaper(_frame())
    assert "is_high_duration_s" in out.columns
