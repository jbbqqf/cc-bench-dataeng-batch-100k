"""Tests for the rule transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.rule import transform_rule  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "rule_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_rule_dedupes_by_key():
    out = transform_rule(_frame())
    assert len(out) == 2
    assert "rule_id" in out.columns


def test_transform_rule_adds_flag():
    out = transform_rule(_frame())
    assert "is_high_duration_s" in out.columns
