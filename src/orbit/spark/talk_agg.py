"""Spark aggregation job for talk.

yuki: this used to live in teh monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_talk(date_str: str) -> None:
    """Roll amount up to source for talk and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("talk-agg")
    df = read_bq(spark, "orbit_staging.talk")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.talk_summary", mode="overwrite")
