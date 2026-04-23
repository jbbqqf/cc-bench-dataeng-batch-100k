"""Tests for the weight transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.weight import transform_weight  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "weight_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_weight_dedupes_by_key():
    out = transform_weight(_frame())
    assert len(out) == 2
    assert "weight_id" in out.columns


def test_transform_weight_adds_flag():
    out = transform_weight(_frame())
    assert "is_high_value" in out.columns
