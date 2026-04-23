"""Tests for the student transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.student import transform_student  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "student_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_student_dedupes_by_key():
    out = transform_student(_frame())
    assert len(out) == 2
    assert "student_id" in out.columns


def test_transform_student_adds_flag():
    out = transform_student(_frame())
    assert "is_high_value" in out.columns
