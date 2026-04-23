"""Tests for the discuss transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.discuss import transform_discuss  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "discuss_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_discuss_dedupes_by_key():
    out = transform_discuss(_frame())
    assert len(out) == 2
    assert "discuss_id" in out.columns


def test_transform_discuss_adds_flag():
    out = transform_discuss(_frame())
    assert "is_high_value" in out.columns
