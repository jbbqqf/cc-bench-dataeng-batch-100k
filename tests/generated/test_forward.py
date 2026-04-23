"""Tests for the forward transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.forward import transform_forward  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "forward_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_forward_dedupes_by_key():
    out = transform_forward(_frame())
    assert len(out) == 2
    assert "forward_id" in out.columns


def test_transform_forward_adds_flag():
    out = transform_forward(_frame())
    assert "is_high_score" in out.columns
