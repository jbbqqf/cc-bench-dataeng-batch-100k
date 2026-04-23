"""Tests for the example transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.example import transform_example  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "example_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_example_dedupes_by_key():
    out = transform_example(_frame())
    assert len(out) == 2
    assert "example_id" in out.columns


def test_transform_example_adds_flag():
    out = transform_example(_frame())
    assert "is_high_value" in out.columns
