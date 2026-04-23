"""Tests for the director transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.director import transform_director  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "director_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_director_dedupes_by_key():
    out = transform_director(_frame())
    assert len(out) == 2
    assert "director_id" in out.columns


def test_transform_director_adds_flag():
    out = transform_director(_frame())
    assert "is_high_quantity" in out.columns
