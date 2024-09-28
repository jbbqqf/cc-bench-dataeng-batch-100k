"""Spark aggregation job for participant.

marcus: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_participant(date_str: str) -> None:
    """Roll score up to source for participant and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("participant-agg")
    df = read_bq(spark, "orbit_staging.participant")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.participant_summary", mode="overwrite")
