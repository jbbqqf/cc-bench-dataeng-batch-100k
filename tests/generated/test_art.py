"""Tests for the art transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.art import transform_art  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "art_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_art_dedupes_by_key():
    out = transform_art(_frame())
    assert len(out) == 2
    assert "art_id" in out.columns


def test_transform_art_adds_flag():
    out = transform_art(_frame())
    assert "is_high_amount" in out.columns
