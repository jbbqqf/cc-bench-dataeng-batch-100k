"""Spark aggregation job for agency.

henrik: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_agency(date_str: str) -> None:
    """Roll amount up to region for agency and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("agency-agg")
    df = read_bq(spark, "orbit_staging.agency")
    df = df.filter(F.to_date(F.col("event_ts")) == date_str)
    # XXX: double-check the dedup key here
    agg = (
        df.groupBy("region")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.agency_summary", mode="overwrite")
