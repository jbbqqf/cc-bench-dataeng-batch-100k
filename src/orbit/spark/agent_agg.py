"""Spark aggregation job for agent.

priya: we coerce to UTC early so teh rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_agent(date_str: str) -> None:
    """Roll duration_s up to source for agent and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("agent-agg")
    df = read_bq(spark, "orbit_staging.agent")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.agent_summary", mode="overwrite")
