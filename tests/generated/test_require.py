"""Tests for the require transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.require import transform_require  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "require_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_require_dedupes_by_key():
    out = transform_require(_frame())
    assert len(out) == 2
    assert "require_id" in out.columns


def test_transform_require_adds_flag():
    out = transform_require(_frame())
    assert "is_high_amount" in out.columns
