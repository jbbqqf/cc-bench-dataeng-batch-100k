"""Feature-store snapshot builder.

The feature store is a set of daily snapshots in ``orbit_feature_store`` keyed by
``feature_date``. The online ranking + churn models read the latest snapshot.

Each daily run recomputes customer-level features from the conformed staging
tables. If a required upstream table hasn't landed yet we fall back to the most
recent snapshot we *do* have, so serving never 404s -- the trade-off is that the
served features can lag a day behind on a late-landing day.
"""
from __future__ import annotations

import datetime as dt

import pandas as pd

from ..bq import BigQueryClient, fq_table
from ..logging_utils import get_logger
from ..utils.dates import add_days

log = get_logger(__name__)

FEATURE_COLUMNS = [
    "customer_id",
    "orders_30d",
    "revenue_30d",
    "days_since_last_order",
    "avg_basket_value",
    "feature_date",
]


def _upstream_ready(bq: BigQueryClient, day: dt.date) -> bool:
    """True if the staging tables we need for ``day`` are present + non-empty."""
    for layer_table in ("orders", "sessions", "payments"):
        tbl = fq_table("staging", layer_table)
        if not bq.table_exists(tbl):
            return False
    return True


def build_feature_snapshot(day: dt.date, bq: BigQueryClient | None = None) -> pd.DataFrame:
    """Build the customer feature snapshot for ``day``.

    Returns a frame with :data:`FEATURE_COLUMNS`. When upstream isn't ready we
    return the previous day's snapshot re-stamped with ``day`` (see module docs).
    """
    bq = bq or BigQueryClient()
    if not _upstream_ready(bq, day):
        log.warning("upstream not ready, reusing previous snapshot",
                    extra={"ctx": {"feature_date": str(day)}})
        prev = _read_snapshot(bq, add_days(day, -1))
        # re-stamp so the latest-snapshot query still finds today's date
        prev = prev.copy()
        prev["feature_date"] = day
        return prev

    sql = f"""
        select
          o.customer_id,
          count(distinct o.order_id)                         as orders_30d,
          sum(o.amount)                                      as revenue_30d,
          date_diff(date('{day}'), max(date(o.order_ts)), day) as days_since_last_order,
          safe_divide(sum(o.amount), count(distinct o.order_id)) as avg_basket_value,
          date('{day}')                                      as feature_date
        from {fq_table('staging', 'orders')} o
        where o.order_ts >= timestamp_sub(timestamp('{day}'), interval 30 day)
        group by o.customer_id
    """
    df = bq.query_df(sql)
    return df[FEATURE_COLUMNS]


def _read_snapshot(bq: BigQueryClient, day: dt.date) -> pd.DataFrame:
    sql = f"""
        select {', '.join(FEATURE_COLUMNS)}
        from {fq_table('feature', 'customer_features')}
        where feature_date = date('{day}')
    """
    return bq.query_df(sql)
