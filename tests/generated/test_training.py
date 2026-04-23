"""Tests for the training transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.training import transform_training  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "training_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_training_dedupes_by_key():
    out = transform_training(_frame())
    assert len(out) == 2
    assert "training_id" in out.columns


def test_transform_training_adds_flag():
    out = transform_training(_frame())
    assert "is_high_quantity" in out.columns
