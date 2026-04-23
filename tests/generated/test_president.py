"""Tests for the president transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.president import transform_president  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "president_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_president_dedupes_by_key():
    out = transform_president(_frame())
    assert len(out) == 2
    assert "president_id" in out.columns


def test_transform_president_adds_flag():
    out = transform_president(_frame())
    assert "is_high_score" in out.columns
