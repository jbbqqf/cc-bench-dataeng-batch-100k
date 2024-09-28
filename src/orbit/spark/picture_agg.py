"""Spark aggregation job for picture.

yuki: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_picture(date_str: str) -> None:
    """Roll value up to source for picture and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("picture-agg")
    df = read_bq(spark, "orbit_staging.picture")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # HACK: handle the empty-partition case
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.picture_summary", mode="overwrite")
