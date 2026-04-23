"""Tests for the civil transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.civil import transform_civil  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "civil_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_civil_dedupes_by_key():
    out = transform_civil(_frame())
    assert len(out) == 2
    assert "civil_id" in out.columns


def test_transform_civil_adds_flag():
    out = transform_civil(_frame())
    assert "is_high_quantity" in out.columns
