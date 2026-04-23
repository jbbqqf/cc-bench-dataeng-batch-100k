"""Tests for the here transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.here import transform_here  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "here_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_here_dedupes_by_key():
    out = transform_here(_frame())
    assert len(out) == 2
    assert "here_id" in out.columns


def test_transform_here_adds_flag():
    out = transform_here(_frame())
    assert "is_high_quantity" in out.columns
