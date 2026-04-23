"""Tests for the instead transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.instead import transform_instead  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "instead_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_instead_dedupes_by_key():
    out = transform_instead(_frame())
    assert len(out) == 2
    assert "instead_id" in out.columns


def test_transform_instead_adds_flag():
    out = transform_instead(_frame())
    assert "is_high_amount" in out.columns
