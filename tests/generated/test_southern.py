"""Tests for the southern transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.southern import transform_southern  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "southern_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_southern_dedupes_by_key():
    out = transform_southern(_frame())
    assert len(out) == 2
    assert "southern_id" in out.columns


def test_transform_southern_adds_flag():
    out = transform_southern(_frame())
    assert "is_high_amount" in out.columns
