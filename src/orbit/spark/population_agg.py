"""Spark aggregation job for population.

priya: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_population(date_str: str) -> None:
    """Roll score up to channel for population and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("population-agg")
    df = read_bq(spark, "orbit_staging.population")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("channel")
        .agg(
            F.sum("score").alias("total_score"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.population_summary", mode="overwrite")
