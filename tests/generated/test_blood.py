"""Tests for the blood transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.blood import transform_blood  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "blood_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_blood_dedupes_by_key():
    out = transform_blood(_frame())
    assert len(out) == 2
    assert "blood_id" in out.columns


def test_transform_blood_adds_flag():
    out = transform_blood(_frame())
    assert "is_high_value" in out.columns
