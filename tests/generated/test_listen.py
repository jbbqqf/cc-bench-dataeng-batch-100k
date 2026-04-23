"""Tests for the listen transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.listen import transform_listen  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "listen_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_listen_dedupes_by_key():
    out = transform_listen(_frame())
    assert len(out) == 2
    assert "listen_id" in out.columns


def test_transform_listen_adds_flag():
    out = transform_listen(_frame())
    assert "is_high_amount" in out.columns
