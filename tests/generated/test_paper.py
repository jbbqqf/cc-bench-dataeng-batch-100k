"""Tests for the paper transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.paper import transform_paper  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "paper_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_paper_dedupes_by_key():
    out = transform_paper(_frame())
    assert len(out) == 2
    assert "paper_id" in out.columns


def test_transform_paper_adds_flag():
    out = transform_paper(_frame())
    assert "is_high_score" in out.columns
