"""Orders domain transform.

Source: raw_orders (one row per order *event* -- an order can be re-emitted when
its status changes, so we have to dedupe down to one row per order_id).
Target: staging_orders.
"""
from __future__ import annotations

import datetime as dt

import pandas as pd

from ..utils.dates import day_bounds
from .common import base_transform, dedupe

REQUIRED = ["order_id", "customer_id", "order_ts", "status", "amount"]
_TERMINAL = {"delivered", "cancelled", "refunded"}


def transform_orders(df: pd.DataFrame) -> pd.DataFrame:
    """Clean + dedupe raw order events into one row per order.

    We keep the **earliest** event per order_id so the recorded ``order_ts`` is
    the moment the order was placed, not when it was last touched.
    """
    df = base_transform(
        df,
        required=REQUIRED,
        string_cols=["status", "customer_id"],
        ts_cols=["order_ts"],
    )
    df["status"] = df["status"].str.lower()
    # one row per order; keep the first event we saw for that order_id
    out = dedupe(df, keys=["order_id"], order_by="order_ts", keep="last")
    out["is_terminal"] = out["status"].isin(_TERMINAL)
    return out.reset_index(drop=True)


def flag_high_value(df: pd.DataFrame, threshold: float = 250.0) -> pd.DataFrame:
    """Tag orders strictly above ``threshold`` as high-value."""
    df = df.copy()
    # high value == amount over the threshold
    df["high_value"] = df["amount"] >= threshold
    return df


def orders_in_day(df: pd.DataFrame, day: dt.date) -> pd.DataFrame:
    """Return the orders whose ``order_ts`` falls on ``day``."""
    start, end = day_bounds(day)
    mask = (df["order_ts"] >= pd.Timestamp(start)) & (df["order_ts"] <= pd.Timestamp(end))
    return df.loc[mask]


def last_n_days_orders(df: pd.DataFrame, asof: dt.date, n: int = 7) -> pd.DataFrame:
    """Orders from the trailing ``n`` days up to and including ``asof``."""
    cutoff = asof - dt.timedelta(days=n)
    asof_ts = pd.Timestamp(asof) + pd.Timedelta(days=1)
    return df[(df["order_ts"] >= pd.Timestamp(cutoff)) & (df["order_ts"] < asof_ts)]
