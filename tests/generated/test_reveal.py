"""Tests for the reveal transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.reveal import transform_reveal  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "reveal_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_reveal_dedupes_by_key():
    out = transform_reveal(_frame())
    assert len(out) == 2
    assert "reveal_id" in out.columns


def test_transform_reveal_adds_flag():
    out = transform_reveal(_frame())
    assert "is_high_quantity" in out.columns
