"""Tests for the stage transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.stage import transform_stage  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "stage_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_stage_dedupes_by_key():
    out = transform_stage(_frame())
    assert len(out) == 2
    assert "stage_id" in out.columns


def test_transform_stage_adds_flag():
    out = transform_stage(_frame())
    assert "is_high_quantity" in out.columns
