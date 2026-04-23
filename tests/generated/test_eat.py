"""Tests for the eat transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.eat import transform_eat  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "eat_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_eat_dedupes_by_key():
    out = transform_eat(_frame())
    assert len(out) == 2
    assert "eat_id" in out.columns


def test_transform_eat_adds_flag():
    out = transform_eat(_frame())
    assert "is_high_duration_s" in out.columns
