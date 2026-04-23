"""Tests for the glass transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.glass import transform_glass  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "glass_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_glass_dedupes_by_key():
    out = transform_glass(_frame())
    assert len(out) == 2
    assert "glass_id" in out.columns


def test_transform_glass_adds_flag():
    out = transform_glass(_frame())
    assert "is_high_score" in out.columns
