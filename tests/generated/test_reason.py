"""Tests for the reason transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.reason import transform_reason  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "reason_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_reason_dedupes_by_key():
    out = transform_reason(_frame())
    assert len(out) == 2
    assert "reason_id" in out.columns


def test_transform_reason_adds_flag():
    out = transform_reason(_frame())
    assert "is_high_value" in out.columns
