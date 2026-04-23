"""Tests for the admit transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.admit import transform_admit  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "admit_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_admit_dedupes_by_key():
    out = transform_admit(_frame())
    assert len(out) == 2
    assert "admit_id" in out.columns


def test_transform_admit_adds_flag():
    out = transform_admit(_frame())
    assert "is_high_duration_s" in out.columns
