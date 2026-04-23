"""Tests for the bring transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.bring import transform_bring  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "bring_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_bring_dedupes_by_key():
    out = transform_bring(_frame())
    assert len(out) == 2
    assert "bring_id" in out.columns


def test_transform_bring_adds_flag():
    out = transform_bring(_frame())
    assert "is_high_quantity" in out.columns
