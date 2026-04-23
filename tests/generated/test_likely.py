"""Tests for the likely transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.likely import transform_likely  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "likely_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_likely_dedupes_by_key():
    out = transform_likely(_frame())
    assert len(out) == 2
    assert "likely_id" in out.columns


def test_transform_likely_adds_flag():
    out = transform_likely(_frame())
    assert "is_high_score" in out.columns
