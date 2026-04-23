"""Tests for the information transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.information import transform_information  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "information_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_information_dedupes_by_key():
    out = transform_information(_frame())
    assert len(out) == 2
    assert "information_id" in out.columns


def test_transform_information_adds_flag():
    out = transform_information(_frame())
    assert "is_high_quantity" in out.columns
