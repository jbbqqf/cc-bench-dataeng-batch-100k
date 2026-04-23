"""Tests for the line transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.line import transform_line  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "line_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_line_dedupes_by_key():
    out = transform_line(_frame())
    assert len(out) == 2
    assert "line_id" in out.columns


def test_transform_line_adds_flag():
    out = transform_line(_frame())
    assert "is_high_quantity" in out.columns
