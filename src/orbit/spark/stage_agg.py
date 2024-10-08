"""Spark aggregation job for stage.

tomasz: we coerce to UTC early so the rest of the pipeline can assume it
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_stage(date_str: str) -> None:
    """Roll quantity up to source for stage and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("stage-agg")
    df = read_bq(spark, "orbit_staging.stage")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    # HACK: handle the empty-partition case
    agg = (
        df.groupBy("source")
        .agg(
            F.sum("quantity").alias("total_quantity"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.stage_summary", mode="overwrite")
