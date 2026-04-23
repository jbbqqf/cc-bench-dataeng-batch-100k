"""Tests for the treat transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.treat import transform_treat  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "treat_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_treat_dedupes_by_key():
    out = transform_treat(_frame())
    assert len(out) == 2
    assert "treat_id" in out.columns


def test_transform_treat_adds_flag():
    out = transform_treat(_frame())
    assert "is_high_quantity" in out.columns
