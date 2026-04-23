"""Shared pytest fixtures for the Orbit unit suite.

These are deliberately tiny in-memory frames -- enough to exercise the pandas
transforms without standing up BigQuery. Anything that needs pandas is guarded
with ``importorskip`` so the suite still *collects* on a slim CI image that only
has the stdlib (we run a fast "collect-only" smoke job there). -- marco
"""
from __future__ import annotations

import datetime as dt

import pytest

# Guard: if pandas isn't installed the fixtures below would explode at import
# time and take the whole collection down with them. Skip the module instead.
pd = pytest.importorskip("pandas")


@pytest.fixture
def raw_orders_frame():
    """A handful of raw order *events* incl. a re-emitted order_id.

    order A1 shows up twice: placed at 09:00 ('pending') then updated at 17:30
    ('delivered'). The dedupe step has to collapse these to a single row.
    """
    return pd.DataFrame(
        [
            # order_id, customer_id, order_ts, status, amount
            ("A1", "c-100", "2024-03-01T09:00:00Z", "pending", 42.0),
            ("A1", "c-100", "2024-03-01T17:30:00Z", "DELIVERED", 42.0),
            ("A2", "c-200", "2024-03-01T11:15:00Z", " paid ", 250.0),
            ("A3", "c-300", "2024-03-02T08:05:00Z", "cancelled", 999.99),
            ("A4", "c-100", "2024-02-26T22:00:00Z", "refunded", 12.5),
        ],
        columns=["order_id", "customer_id", "order_ts", "status", "amount"],
    )


@pytest.fixture
def orders_amounts_frame():
    """Orders with amounts straddling the high-value threshold (250.0)."""
    return pd.DataFrame(
        {
            "order_id": ["o1", "o2", "o3", "o4"],
            "amount": [100.0, 249.99, 250.0, 500.0],
        }
    )


@pytest.fixture
def customer_features_frame():
    """A previous-day feature snapshot used by the fallback path."""
    return pd.DataFrame(
        {
            "customer_id": ["c-100", "c-200"],
            "orders_30d": [3, 1],
            "revenue_30d": [96.5, 250.0],
            "days_since_last_order": [1, 4],
            "avg_basket_value": [32.16, 250.0],
            "feature_date": [dt.date(2024, 2, 29), dt.date(2024, 2, 29)],
        }
    )
