"""Tests for the analysis transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.analysis import transform_analysis  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "analysis_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_analysis_dedupes_by_key():
    out = transform_analysis(_frame())
    assert len(out) == 2
    assert "analysis_id" in out.columns


def test_transform_analysis_adds_flag():
    out = transform_analysis(_frame())
    assert "is_high_value" in out.columns
