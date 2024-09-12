"""Spark aggregation job for film.

priya: amount is already in minor units here, do not divide
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_film(date_str: str) -> None:
    """Roll amount up to source for film and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("film-agg")
    df = read_bq(spark, "orbit_staging.film")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.film_summary", mode="overwrite")
