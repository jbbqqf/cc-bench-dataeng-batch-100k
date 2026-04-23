"""Tests for the guy transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.guy import transform_guy  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "guy_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_guy_dedupes_by_key():
    out = transform_guy(_frame())
    assert len(out) == 2
    assert "guy_id" in out.columns


def test_transform_guy_adds_flag():
    out = transform_guy(_frame())
    assert "is_high_value" in out.columns
