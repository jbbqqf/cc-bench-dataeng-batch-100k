"""Tests for the his transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.his import transform_his  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "his_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_his_dedupes_by_key():
    out = transform_his(_frame())
    assert len(out) == 2
    assert "his_id" in out.columns


def test_transform_his_adds_flag():
    out = transform_his(_frame())
    assert "is_high_duration_s" in out.columns
