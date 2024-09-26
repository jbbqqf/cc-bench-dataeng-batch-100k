"""Spark aggregation job for opportunity.

yuki: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_opportunity(date_str: str) -> None:
    """Roll duration_s up to country for opportunity and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("opportunity-agg")
    df = read_bq(spark, "orbit_staging.opportunity")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.opportunity_summary", mode="overwrite")
