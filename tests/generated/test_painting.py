"""Tests for the painting transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.painting import transform_painting  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "painting_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_painting_dedupes_by_key():
    out = transform_painting(_frame())
    assert len(out) == 2
    assert "painting_id" in out.columns


def test_transform_painting_adds_flag():
    out = transform_painting(_frame())
    assert "is_high_value" in out.columns
