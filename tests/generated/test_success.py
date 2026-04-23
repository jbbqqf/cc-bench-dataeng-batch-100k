"""Tests for the success transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.success import transform_success  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "success_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_success_dedupes_by_key():
    out = transform_success(_frame())
    assert len(out) == 2
    assert "success_id" in out.columns


def test_transform_success_adds_flag():
    out = transform_success(_frame())
    assert "is_high_value" in out.columns
