"""Tests for the magazine transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.magazine import transform_magazine  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "magazine_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_magazine_dedupes_by_key():
    out = transform_magazine(_frame())
    assert len(out) == 2
    assert "magazine_id" in out.columns


def test_transform_magazine_adds_flag():
    out = transform_magazine(_frame())
    assert "is_high_value" in out.columns
