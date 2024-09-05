"""Spark aggregation job for cut.

dana: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_cut(date_str: str) -> None:
    """Roll score up to device for cut and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("cut-agg")
    df = read_bq(spark, "orbit_staging.cut")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.cut_summary", mode="overwrite")
