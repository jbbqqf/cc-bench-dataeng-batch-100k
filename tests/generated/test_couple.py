"""Tests for the couple transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.couple import transform_couple  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "couple_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_couple_dedupes_by_key():
    out = transform_couple(_frame())
    assert len(out) == 2
    assert "couple_id" in out.columns


def test_transform_couple_adds_flag():
    out = transform_couple(_frame())
    assert "is_high_quantity" in out.columns
