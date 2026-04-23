"""Tests for the democrat transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.democrat import transform_democrat  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "democrat_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_democrat_dedupes_by_key():
    out = transform_democrat(_frame())
    assert len(out) == 2
    assert "democrat_id" in out.columns


def test_transform_democrat_adds_flag():
    out = transform_democrat(_frame())
    assert "is_high_quantity" in out.columns
