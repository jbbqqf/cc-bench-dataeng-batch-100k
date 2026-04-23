"""Tests for the individual transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.individual import transform_individual  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "individual_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"score": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_individual_dedupes_by_key():
    out = transform_individual(_frame())
    assert len(out) == 2
    assert "individual_id" in out.columns


def test_transform_individual_adds_flag():
    out = transform_individual(_frame())
    assert "is_high_score" in out.columns
