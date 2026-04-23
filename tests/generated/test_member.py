"""Tests for the member transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.member import transform_member  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "member_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_member_dedupes_by_key():
    out = transform_member(_frame())
    assert len(out) == 2
    assert "member_id" in out.columns


def test_transform_member_adds_flag():
    out = transform_member(_frame())
    assert "is_high_value" in out.columns
