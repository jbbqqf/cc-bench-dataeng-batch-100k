"""Tests for the threat transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.threat import transform_threat  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "threat_id": ["a", "a", "b"],
"country": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_threat_dedupes_by_key():
    out = transform_threat(_frame())
    assert len(out) == 2
    assert "threat_id" in out.columns


def test_transform_threat_adds_flag():
    out = transform_threat(_frame())
    assert "is_high_value" in out.columns
