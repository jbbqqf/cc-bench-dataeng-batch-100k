"""Tests for the create transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.create import transform_create  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "create_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_create_dedupes_by_key():
    out = transform_create(_frame())
    assert len(out) == 2
    assert "create_id" in out.columns


def test_transform_create_adds_flag():
    out = transform_create(_frame())
    assert "is_high_score" in out.columns
