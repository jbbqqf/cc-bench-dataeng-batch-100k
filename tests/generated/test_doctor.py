"""Tests for the doctor transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.doctor import transform_doctor  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "doctor_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_doctor_dedupes_by_key():
    out = transform_doctor(_frame())
    assert len(out) == 2
    assert "doctor_id" in out.columns


def test_transform_doctor_adds_flag():
    out = transform_doctor(_frame())
    assert "is_high_duration_s" in out.columns
