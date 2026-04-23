"""Tests for the serve transform."""
import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms.serve import transform_serve  # noqa: E402


def _frame():
    return pd.DataFrame(
        {
            "serve_id": ["a", "a", "b"],
"region": ["x ", " y", "z"],
"locale": ["x ", " y", "z"],
"value": [1.0, 2.0, 3.0],
            "occurred_at": pd.to_datetime(
                ["2026-01-01", "2026-01-02", "2026-01-01"], utc=True
            ),
        }
    )


def test_transform_serve_dedupes_by_key():
    out = transform_serve(_frame())
    assert len(out) == 2
    assert "serve_id" in out.columns


def test_transform_serve_adds_flag():
    out = transform_serve(_frame())
    assert "is_high_value" in out.columns
