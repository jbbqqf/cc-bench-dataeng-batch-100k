"""Tests for the accept transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.accept import transform_accept  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "accept_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_accept_dedupes_by_key():
    out = transform_accept(_frame())
    assert len(out) == 2
    assert "accept_id" in out.columns


def test_transform_accept_adds_flag():
    out = transform_accept(_frame())
    assert "is_high_value" in out.columns
