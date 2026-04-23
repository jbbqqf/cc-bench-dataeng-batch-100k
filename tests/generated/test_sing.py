"""Tests for the sing transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.sing import transform_sing  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "sing_id": ["a", "a", "b"],
"source": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_sing_dedupes_by_key():
    out = transform_sing(_frame())
    assert len(out) == 2
    assert "sing_id" in out.columns


def test_transform_sing_adds_flag():
    out = transform_sing(_frame())
    assert "is_high_quantity" in out.columns
