"""Tests for the commercial transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.commercial import transform_commercial  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "commercial_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_commercial_dedupes_by_key():
    out = transform_commercial(_frame())
    assert len(out) == 2
    assert "commercial_id" in out.columns


def test_transform_commercial_adds_flag():
    out = transform_commercial(_frame())
    assert "is_high_quantity" in out.columns
