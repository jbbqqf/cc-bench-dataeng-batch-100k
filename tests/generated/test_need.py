"""Tests for the need transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.need import transform_need  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "need_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_need_dedupes_by_key():
    out = transform_need(_frame())
    assert len(out) == 2
    assert "need_id" in out.columns


def test_transform_need_adds_flag():
    out = transform_need(_frame())
    assert "is_high_value" in out.columns
