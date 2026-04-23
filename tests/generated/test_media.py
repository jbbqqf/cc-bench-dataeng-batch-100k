"""Tests for the media transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.media import transform_media  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "media_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_media_dedupes_by_key():
    out = transform_media(_frame())
    assert len(out) == 2
    assert "media_id" in out.columns


def test_transform_media_adds_flag():
    out = transform_media(_frame())
    assert "is_high_amount" in out.columns
