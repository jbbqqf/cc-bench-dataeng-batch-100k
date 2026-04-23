"""Tests for the cell transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.cell import transform_cell  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "cell_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_cell_dedupes_by_key():
    out = transform_cell(_frame())
    assert len(out) == 2
    assert "cell_id" in out.columns


def test_transform_cell_adds_flag():
    out = transform_cell(_frame())
    assert "is_high_amount" in out.columns
