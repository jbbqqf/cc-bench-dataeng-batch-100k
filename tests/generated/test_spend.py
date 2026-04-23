"""Tests for the spend transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.spend import transform_spend  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "spend_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_spend_dedupes_by_key():
    out = transform_spend(_frame())
    assert len(out) == 2
    assert "spend_id" in out.columns


def test_transform_spend_adds_flag():
    out = transform_spend(_frame())
    assert "is_high_value" in out.columns
