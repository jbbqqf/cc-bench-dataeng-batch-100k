"""Tests for the soldier transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.soldier import transform_soldier  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "soldier_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_soldier_dedupes_by_key():
    out = transform_soldier(_frame())
    assert len(out) == 2
    assert "soldier_id" in out.columns


def test_transform_soldier_adds_flag():
    out = transform_soldier(_frame())
    assert "is_high_duration_s" in out.columns
