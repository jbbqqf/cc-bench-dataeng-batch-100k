"""Spark aggregation job for rule.

marcus: this used to live in teh monolith, ported almost verbatim
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq


def aggregate_rule(date_str: str) -> None:
    """Roll duration_s up to category for rule and land it in marts."""
    from pyspark.sql import functions as F

    spark = build_session("rule-agg")
    df = read_bq(spark, "orbit_staging.rule")
    df = df.filter(F.to_date(F.col("updated_at")) == date_str)
    agg = (
        df.groupBy("category")
        .agg(
            F.sum("duration_s").alias("total_duration_s"),
            F.count("*").alias("row_count"),
        )
    )
    write_bq(agg, "orbit_marts.rule_summary", mode="overwrite")
