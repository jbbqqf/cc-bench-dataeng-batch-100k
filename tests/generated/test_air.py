"""Tests for the air transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.air import transform_air  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "air_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_air_dedupes_by_key():
    out = transform_air(_frame())
    assert len(out) == 2
    assert "air_id" in out.columns


def test_transform_air_adds_flag():
    out = transform_air(_frame())
    assert "is_high_score" in out.columns
