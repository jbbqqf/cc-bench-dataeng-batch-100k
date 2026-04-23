"""Tests for the imagine transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.imagine import transform_imagine  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "imagine_id": ["a", "a", "b"],
"category": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"amount": [1.0, 2.0, 3.0],
            "updated_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_imagine_dedupes_by_key():
    out = transform_imagine(_frame())
    assert len(out) == 2
    assert "imagine_id" in out.columns


def test_transform_imagine_adds_flag():
    out = transform_imagine(_frame())
    assert "is_high_amount" in out.columns
