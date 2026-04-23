"""Tests for orbit.utils.validation."""
from __future__ import annotations

import pytest

pd = pytest.importorskip("pandas")

from orbit.utils import validation  # noqa: E402  (import after the skip guard)


def _frame():
    return pd.DataFrame(
        {
            "order_id": ["o1", "o2", "o3"],
            "amount": [10.0, None, 30.0],
        }
    )


def test_require_columns_ok():
    # all present -> no raise
    validation.require_columns(_frame(), ["order_id", "amount"])


def test_require_columns_missing_raises():
    with pytest.raises(validation.SchemaError) as ei:
        validation.require_columns(_frame(), ["order_id", "customer_id", "status"])
    # error lists the missing ones, sorted
    msg = str(ei.value)
    assert "customer_id" in msg and "status" in msg
    assert "order_id" not in msg


def test_non_null_ratio():
    # 2 of 3 amounts are present
    assert validation.non_null_ratio(_frame(), "amount") == pytest.approx(2 / 3)


def test_non_null_ratio_empty_frame_is_zero():
    empty = pd.DataFrame({"amount": pd.Series([], dtype="float64")})
    assert validation.non_null_ratio(empty, "amount") == 0.0


def test_assert_unique_passes_on_unique_keys():
    validation.assert_unique(_frame(), ["order_id"])


def test_assert_unique_raises_on_dupes():
    duped = pd.DataFrame({"order_id": ["o1", "o1", "o2"]})
    with pytest.raises(validation.SchemaError):
        validation.assert_unique(duped, ["order_id"])
