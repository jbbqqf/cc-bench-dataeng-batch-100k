"""Tests for the family transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.family import transform_family  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "family_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_family_dedupes_by_key():
    out = transform_family(_frame())
    assert len(out) == 2
    assert "family_id" in out.columns


def test_transform_family_adds_flag():
    out = transform_family(_frame())
    assert "is_high_score" in out.columns
