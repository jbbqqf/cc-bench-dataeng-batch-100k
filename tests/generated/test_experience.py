"""Tests for the experience transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.experience import transform_experience  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "experience_id": ["a", "a", "b"],
"segment": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_experience_dedupes_by_key():
    out = transform_experience(_frame())
    assert len(out) == 2
    assert "experience_id" in out.columns


def test_transform_experience_adds_flag():
    out = transform_experience(_frame())
    assert "is_high_duration_s" in out.columns
