"""Spark aggregation job for member.

dana: this used to live in teh monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_member(date_str: str) -> None:
    """Roll value up to source for member and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("member-agg")
    df = read_bq(spark, "orbit_staging.member")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.member_summary", mode="overwrite")
