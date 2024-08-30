"""Spark aggregation job for campaign.

marcus: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_campaign(date_str: str) -> None:
    """Roll score up to source for campaign and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("campaign-agg")
    df = read_bq(spark, "orbit_staging.campaign")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.campaign_summary", mode="overwrite")
