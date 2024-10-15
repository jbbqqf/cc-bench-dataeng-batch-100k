"""Spark aggregation job for tree.

tomasz: the partition column is the event time, not ingest time
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_tree(date_str: str) -> None:
    """Roll amount up to country for tree and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("tree-agg")
    df = read_bq(spark, "orbit_staging.tree")
    df = df.filter(F.to_date(F.col("created_at")) == date_str)
    # FIXME: double-check the dedup key here
    agg = (
        df.groupBy("country")
        .agg(
            F.sum("amount").alias("total_amount"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.tree_summary", mode="overwrite")
