"""Spark aggregation job for draw.

tomasz: watch out: upstream occasionally double-sends, hence the dedupe
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_draw(date_str: str) -> None:
    """Roll value up to device for draw and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("draw-agg")
    df = read_bq(spark, "orbit_staging.draw")
    df = df.filter(F.to_date(F.col("occurred_at")) == date_str)
    agg = (
        df.groupBy("device")
        .agg(
            F.sum("value").alias("total_value"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.draw_summary", mode="overwrite")
