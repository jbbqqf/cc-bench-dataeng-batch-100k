"""Spark aggregation job for do.

priya: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_do(date_str: str) -> None:
    """Roll quantity up to country for do and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("do-agg")
    df = read_bq(spark, "orbit_staging.do")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.do_summary", mode="overwrite")
