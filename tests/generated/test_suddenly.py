"""Tests for the suddenly transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.suddenly import transform_suddenly  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "suddenly_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_suddenly_dedupes_by_key():
    out = transform_suddenly(_frame())
    assert len(out) == 2
    assert "suddenly_id" in out.columns


def test_transform_suddenly_adds_flag():
    out = transform_suddenly(_frame())
    assert "is_high_quantity" in out.columns
