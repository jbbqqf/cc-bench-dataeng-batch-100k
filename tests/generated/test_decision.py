"""Tests for the decision transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.decision import transform_decision  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "decision_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_decision_dedupes_by_key():
    out = transform_decision(_frame())
    assert len(out) == 2
    assert "decision_id" in out.columns


def test_transform_decision_adds_flag():
    out = transform_decision(_frame())
    assert "is_high_quantity" in out.columns
