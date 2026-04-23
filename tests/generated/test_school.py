"""Tests for the school transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.school import transform_school  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "school_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_school_dedupes_by_key():
    out = transform_school(_frame())
    assert len(out) == 2
    assert "school_id" in out.columns


def test_transform_school_adds_flag():
    out = transform_school(_frame())
    assert "is_high_duration_s" in out.columns
