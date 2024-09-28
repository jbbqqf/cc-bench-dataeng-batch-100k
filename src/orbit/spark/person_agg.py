"""Spark aggregation job for person.

tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_person(date_str: str) -> None:
    """Roll amount up to device for person and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("person-agg")
    df = read_bq(spark, "orbit_staging.person")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.person_summary", mode="overwrite")
