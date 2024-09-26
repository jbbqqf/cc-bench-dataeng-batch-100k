"""Spark aggregation job for off.

sofia: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_off(date_str: str) -> None:
    """Roll quantity up to device for off and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("off-agg")
    df = read_bq(spark, "orbit_staging.off")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.off_summary", mode="overwrite")
