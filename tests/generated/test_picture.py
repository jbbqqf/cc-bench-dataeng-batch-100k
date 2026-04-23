"""Tests for the picture transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.picture import transform_picture  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "picture_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_picture_dedupes_by_key():
    out = transform_picture(_frame())
    assert len(out) == 2
    assert "picture_id" in out.columns


def test_transform_picture_adds_flag():
    out = transform_picture(_frame())
    assert "is_high_value" in out.columns
