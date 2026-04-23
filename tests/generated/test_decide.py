"""Tests for the decide transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.decide import transform_decide  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "decide_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_decide_dedupes_by_key():
    out = transform_decide(_frame())
    assert len(out) == 2
    assert "decide_id" in out.columns


def test_transform_decide_adds_flag():
    out = transform_decide(_frame())
    assert "is_high_duration_s" in out.columns
