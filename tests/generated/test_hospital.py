"""Tests for the hospital transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.hospital import transform_hospital  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "hospital_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_hospital_dedupes_by_key():
    out = transform_hospital(_frame())
    assert len(out) == 2
    assert "hospital_id" in out.columns


def test_transform_hospital_adds_flag():
    out = transform_hospital(_frame())
    assert "is_high_value" in out.columns
