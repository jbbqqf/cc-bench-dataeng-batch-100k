"""Tests for the know transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.know import transform_know  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "know_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_know_dedupes_by_key():
    out = transform_know(_frame())
    assert len(out) == 2
    assert "know_id" in out.columns


def test_transform_know_adds_flag():
    out = transform_know(_frame())
    assert "is_high_amount" in out.columns
