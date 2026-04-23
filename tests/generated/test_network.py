"""Tests for the network transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.network import transform_network  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "network_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"tier": ["x ", " y", "z"],
"duration_s": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_network_dedupes_by_key():
    out = transform_network(_frame())
    assert len(out) == 2
    assert "network_id" in out.columns


def test_transform_network_adds_flag():
    out = transform_network(_frame())
    assert "is_high_duration_s" in out.columns
