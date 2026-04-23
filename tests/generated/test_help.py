"""Tests for the help transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.help import transform_help  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "help_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_help_dedupes_by_key():
    out = transform_help(_frame())
    assert len(out) == 2
    assert "help_id" in out.columns


def test_transform_help_adds_flag():
    out = transform_help(_frame())
    assert "is_high_amount" in out.columns
