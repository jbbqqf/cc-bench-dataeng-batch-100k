"""Tests for the law transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.law import transform_law  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "law_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_law_dedupes_by_key():
    out = transform_law(_frame())
    assert len(out) == 2
    assert "law_id" in out.columns


def test_transform_law_adds_flag():
    out = transform_law(_frame())
    assert "is_high_quantity" in out.columns
