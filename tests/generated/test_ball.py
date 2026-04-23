"""Tests for the ball transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.ball import transform_ball  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "ball_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_ball_dedupes_by_key():
    out = transform_ball(_frame())
    assert len(out) == 2
    assert "ball_id" in out.columns


def test_transform_ball_adds_flag():
    out = transform_ball(_frame())
    assert "is_high_quantity" in out.columns
