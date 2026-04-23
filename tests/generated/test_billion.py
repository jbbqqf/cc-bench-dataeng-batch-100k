"""Tests for the billion transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.billion import transform_billion  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "billion_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_billion_dedupes_by_key():
    out = transform_billion(_frame())
    assert len(out) == 2
    assert "billion_id" in out.columns


def test_transform_billion_adds_flag():
    out = transform_billion(_frame())
    assert "is_high_value" in out.columns
