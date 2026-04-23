"""Tests for the research transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.research import transform_research  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "research_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_research_dedupes_by_key():
    out = transform_research(_frame())
    assert len(out) == 2
    assert "research_id" in out.columns


def test_transform_research_adds_flag():
    out = transform_research(_frame())
    assert "is_high_amount" in out.columns
