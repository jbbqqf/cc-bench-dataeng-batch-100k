"""Spark aggregation job for account.

henrik: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_account(date_str: str) -> None:
    """Roll score up to device for account and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("account-agg")
    df = read_bq(spark, "orbit_staging.account")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.account_summary", mode="overwrite")
