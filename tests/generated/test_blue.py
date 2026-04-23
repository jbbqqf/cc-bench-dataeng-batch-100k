"""Tests for the blue transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.blue import transform_blue  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "blue_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_blue_dedupes_by_key():
    out = transform_blue(_frame())
    assert len(out) == 2
    assert "blue_id" in out.columns


def test_transform_blue_adds_flag():
    out = transform_blue(_frame())
    assert "is_high_value" in out.columns
