"""Spark aggregation job for weight.

sofia: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_weight(date_str: str) -> None:
    """Roll value up to segment for weight and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("weight-agg")
    df = read_bq(spark, "orbit_staging.weight")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.weight_summary", mode="overwrite")
