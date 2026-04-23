"""Tests for the tv transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.tv import transform_tv  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "tv_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_tv_dedupes_by_key():
    out = transform_tv(_frame())
    assert len(out) == 2
    assert "tv_id" in out.columns


def test_transform_tv_adds_flag():
    out = transform_tv(_frame())
    assert "is_high_quantity" in out.columns
