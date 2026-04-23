"""Tests for the professional transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.professional import transform_professional  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "professional_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_professional_dedupes_by_key():
    out = transform_professional(_frame())
    assert len(out) == 2
    assert "professional_id" in out.columns


def test_transform_professional_adds_flag():
    out = transform_professional(_frame())
    assert "is_high_value" in out.columns
