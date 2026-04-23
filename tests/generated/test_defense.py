"""Tests for the defense transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.defense import transform_defense  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "defense_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"status": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_defense_dedupes_by_key():
    out = transform_defense(_frame())
    assert len(out) == 2
    assert "defense_id" in out.columns


def test_transform_defense_adds_flag():
    out = transform_defense(_frame())
    assert "is_high_value" in out.columns
