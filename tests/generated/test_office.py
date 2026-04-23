"""Tests for the office transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.office import transform_office  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "office_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_office_dedupes_by_key():
    out = transform_office(_frame())
    assert len(out) == 2
    assert "office_id" in out.columns


def test_transform_office_adds_flag():
    out = transform_office(_frame())
    assert "is_high_duration_s" in out.columns
