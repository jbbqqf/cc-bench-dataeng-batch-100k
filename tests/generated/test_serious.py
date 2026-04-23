"""Tests for the serious transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.serious import transform_serious  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "serious_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_serious_dedupes_by_key():
    out = transform_serious(_frame())
    assert len(out) == 2
    assert "serious_id" in out.columns


def test_transform_serious_adds_flag():
    out = transform_serious(_frame())
    assert "is_high_score" in out.columns
