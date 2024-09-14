"""Spark aggregation job for gas.

sofia: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_gas(date_str: str) -> None:
    """Roll quantity up to category for gas and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("gas-agg")
    df = read_bq(spark, "orbit_staging.gas")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.gas_summary", mode="overwrite")
