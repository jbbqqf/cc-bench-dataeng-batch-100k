"""Tests for orbit.transforms.features.

We never touch real BigQuery here -- a tiny fake client stands in for it so we
can drive both the happy path and the late-landing fallback path. The fake only
implements the surface ``build_feature_snapshot`` actually calls.
"""
from __future__ import annotations

import datetime as dt

import pytest

pd = pytest.importorskip("pandas")

from orbit.transforms import features  # noqa: E402  (import after the skip guard)


class _FakeBQ:
    """Stand-in for orbit.bq.BigQueryClient.

    ``tables_present`` toggles the upstream-ready check; ``df`` is whatever a
    query should hand back.
    """

    def __init__(self, *, tables_present: bool, df: pd.DataFrame):
        self.tables_present = tables_present
        self._df = df
        self.queries: list[str] = []

    def table_exists(self, table: str) -> bool:
        return self.tables_present

    def query_df(self, sql: str, params=None) -> pd.DataFrame:
        self.queries.append(sql)
        return self._df.copy()


def test_happy_path_returns_feature_columns():
    day = dt.date(2024, 3, 1)
    # the query result already carries the full feature schema
    result = pd.DataFrame(
        {
            "customer_id": ["c-1", "c-2"],
            "orders_30d": [4, 1],
            "revenue_30d": [400.0, 90.0],
            "days_since_last_order": [0, 5],
            "avg_basket_value": [100.0, 90.0],
            "feature_date": [day, day],
            # an extra column should be dropped by the FEATURE_COLUMNS projection
            "scratch": ["x", "y"],
        }
    )
    bq = _FakeBQ(tables_present=True, df=result)
    out = features.build_feature_snapshot(day, bq=bq)
    assert list(out.columns) == features.FEATURE_COLUMNS
    assert len(out) == 2
    assert len(bq.queries) == 1


def test_fallback_reuses_previous_snapshot_restamped(customer_features_frame):
    day = dt.date(2024, 3, 1)
    prev = customer_features_frame  # stamped with feature_date 2024-02-29
    bq = _FakeBQ(tables_present=False, df=prev)
    out = features.build_feature_snapshot(day, bq=bq)
    # fell back to yesterday's rows but re-stamped to today's feature_date
    assert (out["feature_date"] == day).all()
    assert set(out["customer_id"]) == {"c-100", "c-200"}


def test_fallback_does_not_mutate_source_frame(customer_features_frame):
    # the builder copies before re-stamping, so the original snapshot frame the
    # fake handed back keeps its own feature_date untouched.
    day = dt.date(2024, 3, 1)
    original_dates = list(customer_features_frame["feature_date"])
    bq = _FakeBQ(tables_present=False, df=customer_features_frame)
    features.build_feature_snapshot(day, bq=bq)
    assert list(customer_features_frame["feature_date"]) == original_dates
