"""Tests for the theory transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.theory import transform_theory  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "theory_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_theory_dedupes_by_key():
    out = transform_theory(_frame())
    assert len(out) == 2
    assert "theory_id" in out.columns


def test_transform_theory_adds_flag():
    out = transform_theory(_frame())
    assert "is_high_score" in out.columns
