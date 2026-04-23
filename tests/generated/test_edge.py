"""Tests for the edge transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.edge import transform_edge  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "edge_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_edge_dedupes_by_key():
    out = transform_edge(_frame())
    assert len(out) == 2
    assert "edge_id" in out.columns


def test_transform_edge_adds_flag():
    out = transform_edge(_frame())
    assert "is_high_score" in out.columns
