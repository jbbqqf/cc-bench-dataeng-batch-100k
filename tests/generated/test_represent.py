"""Tests for the represent transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.represent import transform_represent  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "represent_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_represent_dedupes_by_key():
    out = transform_represent(_frame())
    assert len(out) == 2
    assert "represent_id" in out.columns


def test_transform_represent_adds_flag():
    out = transform_represent(_frame())
    assert "is_high_quantity" in out.columns
