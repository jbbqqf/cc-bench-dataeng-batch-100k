"""Spark aggregation job for cost.

dana: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_cost(date_str: str) -> None:
    """Roll duration_s up to source for cost and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("cost-agg")
    df = read_bq(spark, "orbit_staging.cost")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # FIXME: magic number, pull from config
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.cost_summary", mode="overwrite")
