"""Tests for the ever transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.ever import transform_ever  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "ever_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_ever_dedupes_by_key():
    out = transform_ever(_frame())
    assert len(out) == 2
    assert "ever_id" in out.columns


def test_transform_ever_adds_flag():
    out = transform_ever(_frame())
    assert "is_high_value" in out.columns
