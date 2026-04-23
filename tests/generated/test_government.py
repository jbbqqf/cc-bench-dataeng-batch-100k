"""Tests for the government transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.government import transform_government  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "government_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_government_dedupes_by_key():
    out = transform_government(_frame())
    assert len(out) == 2
    assert "government_id" in out.columns


def test_transform_government_adds_flag():
    out = transform_government(_frame())
    assert "is_high_quantity" in out.columns
