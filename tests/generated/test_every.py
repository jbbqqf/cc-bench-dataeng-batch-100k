"""Tests for the every transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.every import transform_every  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "every_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_every_dedupes_by_key():
    out = transform_every(_frame())
    assert len(out) == 2
    assert "every_id" in out.columns


def test_transform_every_adds_flag():
    out = transform_every(_frame())
    assert "is_high_duration_s" in out.columns
