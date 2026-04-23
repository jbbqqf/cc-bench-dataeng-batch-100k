"""Tests for the project transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.project import transform_project  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "project_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"currency": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_project_dedupes_by_key():
    out = transform_project(_frame())
    assert len(out) == 2
    assert "project_id" in out.columns


def test_transform_project_adds_flag():
    out = transform_project(_frame())
    assert "is_high_score" in out.columns
