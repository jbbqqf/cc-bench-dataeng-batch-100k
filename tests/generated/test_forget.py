"""Tests for the forget transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.forget import transform_forget  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "forget_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_forget_dedupes_by_key():
    out = transform_forget(_frame())
    assert len(out) == 2
    assert "forget_id" in out.columns


def test_transform_forget_adds_flag():
    out = transform_forget(_frame())
    assert "is_high_quantity" in out.columns
