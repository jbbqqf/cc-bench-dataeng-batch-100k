"""Tests for the partner transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.partner import transform_partner  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "partner_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_partner_dedupes_by_key():
    out = transform_partner(_frame())
    assert len(out) == 2
    assert "partner_id" in out.columns


def test_transform_partner_adds_flag():
    out = transform_partner(_frame())
    assert "is_high_amount" in out.columns
