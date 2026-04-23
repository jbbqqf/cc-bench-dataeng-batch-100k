"""Tests for the visit transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.visit import transform_visit  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "visit_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_visit_dedupes_by_key():
    out = transform_visit(_frame())
    assert len(out) == 2
    assert "visit_id" in out.columns


def test_transform_visit_adds_flag():
    out = transform_visit(_frame())
    assert "is_high_value" in out.columns
