"""Tests for the might transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.might import transform_might  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "might_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_might_dedupes_by_key():
    out = transform_might(_frame())
    assert len(out) == 2
    assert "might_id" in out.columns


def test_transform_might_adds_flag():
    out = transform_might(_frame())
    assert "is_high_value" in out.columns
