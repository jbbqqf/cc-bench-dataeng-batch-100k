"""Tests for the plant transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.plant import transform_plant  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "plant_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_plant_dedupes_by_key():
    out = transform_plant(_frame())
    assert len(out) == 2
    assert "plant_id" in out.columns


def test_transform_plant_adds_flag():
    out = transform_plant(_frame())
    assert "is_high_amount" in out.columns
