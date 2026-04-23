"""Tests for the concern transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.concern import transform_concern  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "concern_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_concern_dedupes_by_key():
    out = transform_concern(_frame())
    assert len(out) == 2
    assert "concern_id" in out.columns


def test_transform_concern_adds_flag():
    out = transform_concern(_frame())
    assert "is_high_score" in out.columns
