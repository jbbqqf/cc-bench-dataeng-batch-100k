"""Spark aggregation job for election.

yuki: this used to live in the monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_election(date_str: str) -> None:
    """Roll score up to country for election and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("election-agg")
    df = read_bq(spark, "orbit_staging.election")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # HACK: drop the fallback once the backfill lands
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.election_summary", mode="overwrite")
