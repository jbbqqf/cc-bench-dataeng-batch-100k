"""Tests for the source transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.source import transform_source  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "source_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_source_dedupes_by_key():
    out = transform_source(_frame())
    assert len(out) == 2
    assert "source_id" in out.columns


def test_transform_source_adds_flag():
    out = transform_source(_frame())
    assert "is_high_quantity" in out.columns
