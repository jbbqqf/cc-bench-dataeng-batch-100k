"""Tests for the language transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.language import transform_language  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "language_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_language_dedupes_by_key():
    out = transform_language(_frame())
    assert len(out) == 2
    assert "language_id" in out.columns


def test_transform_language_adds_flag():
    out = transform_language(_frame())
    assert "is_high_amount" in out.columns
