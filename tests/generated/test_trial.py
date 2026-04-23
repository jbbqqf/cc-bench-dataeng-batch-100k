"""Tests for the trial transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.trial import transform_trial  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "trial_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "event_ts": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_trial_dedupes_by_key():
    out = transform_trial(_frame())
    assert len(out) == 2
    assert "trial_id" in out.columns


def test_transform_trial_adds_flag():
    out = transform_trial(_frame())
    assert "is_high_duration_s" in out.columns
