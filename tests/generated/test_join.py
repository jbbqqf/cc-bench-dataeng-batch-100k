"""Tests for the join transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.join import transform_join  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "join_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_join_dedupes_by_key():
    out = transform_join(_frame())
    assert len(out) == 2
    assert "join_id" in out.columns


def test_transform_join_adds_flag():
    out = transform_join(_frame())
    assert "is_high_amount" in out.columns
