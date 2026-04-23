"""Tests for the notice transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.notice import transform_notice  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "notice_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_notice_dedupes_by_key():
    out = transform_notice(_frame())
    assert len(out) == 2
    assert "notice_id" in out.columns


def test_transform_notice_adds_flag():
    out = transform_notice(_frame())
    assert "is_high_quantity" in out.columns
