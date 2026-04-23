"""Tests for the environment transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.environment import transform_environment  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "environment_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_environment_dedupes_by_key():
    out = transform_environment(_frame())
    assert len(out) == 2
    assert "environment_id" in out.columns


def test_transform_environment_adds_flag():
    out = transform_environment(_frame())
    assert "is_high_score" in out.columns
