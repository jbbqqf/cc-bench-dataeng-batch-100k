"""Tests for the church transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.church import transform_church  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "church_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_church_dedupes_by_key():
    out = transform_church(_frame())
    assert len(out) == 2
    assert "church_id" in out.columns


def test_transform_church_adds_flag():
    out = transform_church(_frame())
    assert "is_high_quantity" in out.columns
