"""BigQuery table schemas for the tables we create from code (load jobs).

Dataform-managed tables define their own schema in ``.sqlx``; these are only the
tables the Python load path writes directly.
"""
from __future__ import annotations

# (name, type, mode) triples -- mode defaults to NULLABLE
STAGING_ORDERS = [
    ("order_id", "STRING", "REQUIRED"),
    ("customer_id", "STRING", "REQUIRED"),
    ("order_ts", "TIMESTAMP", "REQUIRED"),
    ("status", "STRING", "NULLABLE"),
    ("amount", "NUMERIC", "NULLABLE"),
    ("is_terminal", "BOOL", "NULLABLE"),
]

STAGING_SESSIONS = [
    ("user_id", "STRING", "REQUIRED"),
    ("session_id", "STRING", "REQUIRED"),
    ("session_start", "TIMESTAMP", "REQUIRED"),
    ("session_end", "TIMESTAMP", "REQUIRED"),
    ("event_count", "INT64", "NULLABLE"),
    ("distinct_pages", "INT64", "NULLABLE"),
]

CUSTOMER_FEATURES = [
    ("customer_id", "STRING", "REQUIRED"),
    ("orders_30d", "INT64", "NULLABLE"),
    ("revenue_30d", "NUMERIC", "NULLABLE"),
    ("days_since_last_order", "INT64", "NULLABLE"),
    ("avg_basket_value", "NUMERIC", "NULLABLE"),
    ("feature_date", "DATE", "REQUIRED"),
]


def to_bq_schema(triples):
    """Convert our (name, type, mode) triples to bigquery.SchemaField objects."""
    from google.cloud import bigquery

    return [bigquery.SchemaField(n, t, mode=m) for (n, t, m) in triples]
