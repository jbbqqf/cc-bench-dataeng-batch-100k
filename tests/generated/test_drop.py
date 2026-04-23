"""Tests for the drop transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.drop import transform_drop  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "drop_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_drop_dedupes_by_key():
    out = transform_drop(_frame())
    assert len(out) == 2
    assert "drop_id" in out.columns


def test_transform_drop_adds_flag():
    out = transform_drop(_frame())
    assert "is_high_value" in out.columns
