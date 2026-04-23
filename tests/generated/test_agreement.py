"""Tests for the agreement transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.agreement import transform_agreement  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "agreement_id": ["a", "a", "b"],
"device": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "created_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_agreement_dedupes_by_key():
    out = transform_agreement(_frame())
    assert len(out) == 2
    assert "agreement_id" in out.columns


def test_transform_agreement_adds_flag():
    out = transform_agreement(_frame())
    assert "is_high_value" in out.columns
