"""Tests for the relationship transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.relationship import transform_relationship  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "relationship_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_relationship_dedupes_by_key():
    out = transform_relationship(_frame())
    assert len(out) == 2
    assert "relationship_id" in out.columns


def test_transform_relationship_adds_flag():
    out = transform_relationship(_frame())
    assert "is_high_value" in out.columns
