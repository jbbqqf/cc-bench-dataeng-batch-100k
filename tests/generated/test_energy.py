"""Tests for the energy transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.energy import transform_energy  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "energy_id": ["a", "a", "b"],
"channel": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"quantity": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_energy_dedupes_by_key():
    out = transform_energy(_frame())
    assert len(out) == 2
    assert "energy_id" in out.columns


def test_transform_energy_adds_flag():
    out = transform_energy(_frame())
    assert "is_high_quantity" in out.columns
