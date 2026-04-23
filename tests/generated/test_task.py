"""Tests for the task transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.task import transform_task  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "task_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_task_dedupes_by_key():
    out = transform_task(_frame())
    assert len(out) == 2
    assert "task_id" in out.columns


def test_transform_task_adds_flag():
    out = transform_task(_frame())
    assert "is_high_duration_s" in out.columns
