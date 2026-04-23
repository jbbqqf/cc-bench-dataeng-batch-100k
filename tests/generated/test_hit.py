"""Tests for the hit transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.hit import transform_hit  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "hit_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_hit_dedupes_by_key():
    out = transform_hit(_frame())
    assert len(out) == 2
    assert "hit_id" in out.columns


def test_transform_hit_adds_flag():
    out = transform_hit(_frame())
    assert "is_high_quantity" in out.columns
