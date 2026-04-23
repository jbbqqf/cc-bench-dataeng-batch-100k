"""Tests for the agree transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.agree import transform_agree  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "agree_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_agree_dedupes_by_key():
    out = transform_agree(_frame())
    assert len(out) == 2
    assert "agree_id" in out.columns


def test_transform_agree_adds_flag():
    out = transform_agree(_frame())
    assert "is_high_quantity" in out.columns
