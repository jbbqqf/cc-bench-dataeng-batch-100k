"""Tests for the compare transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.compare import transform_compare  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "compare_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_compare_dedupes_by_key():
    out = transform_compare(_frame())
    assert len(out) == 2
    assert "compare_id" in out.columns


def test_transform_compare_adds_flag():
    out = transform_compare(_frame())
    assert "is_high_value" in out.columns
