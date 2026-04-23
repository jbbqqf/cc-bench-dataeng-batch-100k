"""Tests for the agency transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.agency import transform_agency  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "agency_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_agency_dedupes_by_key():
    out = transform_agency(_frame())
    assert len(out) == 2
    assert "agency_id" in out.columns


def test_transform_agency_adds_flag():
    out = transform_agency(_frame())
    assert "is_high_amount" in out.columns
