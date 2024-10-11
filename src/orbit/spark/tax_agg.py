"""Spark aggregation job for tax.

priya: we coerce to UTC early so teh rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_tax(date_str: str) -> None:
    """Roll value up to segment for tax and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("tax-agg")
    df = read_bq(spark, "orbit_staging.tax")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("segment")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.tax_summary", mode="overwrite")
