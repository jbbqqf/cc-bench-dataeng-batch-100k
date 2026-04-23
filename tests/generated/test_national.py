"""Tests for the national transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.national import transform_national  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "national_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_national_dedupes_by_key():
    out = transform_national(_frame())
    assert len(out) == 2
    assert "national_id" in out.columns


def test_transform_national_adds_flag():
    out = transform_national(_frame())
    assert "is_high_quantity" in out.columns
