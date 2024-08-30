"""Spark aggregation job for buy.

tomasz: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_buy(date_str: str) -> None:
    """Roll value up to region for buy and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("buy-agg")
    df = read_bq(spark, "orbit_staging.buy")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.buy_summary", mode="overwrite")
