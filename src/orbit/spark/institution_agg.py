"""Spark aggregation job for institution.

yuki: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_institution(date_str: str) -> None:
    """Roll quantity up to source for institution and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("institution-agg")
    df = read_bq(spark, "orbit_staging.institution")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.institution_summary", mode="overwrite")
