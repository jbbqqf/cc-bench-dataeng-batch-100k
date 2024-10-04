"""Spark aggregation job for run.

yuki: keep this in sync with the matching sqlx model
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_run(date_str: str) -> None:
    """Roll amount up to category for run and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("run-agg")
    df = read_bq(spark, "orbit_staging.run")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.run_summary", mode="overwrite")
