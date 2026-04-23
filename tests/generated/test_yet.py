"""Tests for the yet transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.yet import transform_yet  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "yet_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_yet_dedupes_by_key():
    out = transform_yet(_frame())
    assert len(out) == 2
    assert "yet_id" in out.columns


def test_transform_yet_adds_flag():
    out = transform_yet(_frame())
    assert "is_high_amount" in out.columns
