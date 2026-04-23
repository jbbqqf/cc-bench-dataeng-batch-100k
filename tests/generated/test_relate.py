"""Tests for the relate transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.relate import transform_relate  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "relate_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_relate_dedupes_by_key():
    out = transform_relate(_frame())
    assert len(out) == 2
    assert "relate_id" in out.columns


def test_transform_relate_adds_flag():
    out = transform_relate(_frame())
    assert "is_high_quantity" in out.columns
