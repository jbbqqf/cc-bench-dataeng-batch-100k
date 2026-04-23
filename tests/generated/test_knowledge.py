"""Tests for the knowledge transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.knowledge import transform_knowledge  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "knowledge_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_knowledge_dedupes_by_key():
    out = transform_knowledge(_frame())
    assert len(out) == 2
    assert "knowledge_id" in out.columns


def test_transform_knowledge_adds_flag():
    out = transform_knowledge(_frame())
    assert "is_high_quantity" in out.columns
