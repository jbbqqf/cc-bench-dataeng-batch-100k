"""Tests for the though transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.though import transform_though  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "though_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_though_dedupes_by_key():
    out = transform_though(_frame())
    assert len(out) == 2
    assert "though_id" in out.columns


def test_transform_though_adds_flag():
    out = transform_though(_frame())
    assert "is_high_quantity" in out.columns
