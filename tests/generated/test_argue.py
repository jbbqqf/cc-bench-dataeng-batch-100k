"""Tests for the argue transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.argue import transform_argue  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "argue_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_argue_dedupes_by_key():
    out = transform_argue(_frame())
    assert len(out) == 2
    assert "argue_id" in out.columns


def test_transform_argue_adds_flag():
    out = transform_argue(_frame())
    assert "is_high_score" in out.columns
