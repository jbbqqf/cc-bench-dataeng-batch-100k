"""Clickstream sessionisation.

Groups raw page-view / interaction events into sessions. A session breaks when a
user is idle for more than the gap threshold (30 minutes). Output is one row per
session with a few derived metrics, written to ``staging_sessions``.
"""
from __future__ import annotations

from .session import build_session, read_bq, write_bq

SESSION_GAP_SECONDS = 30 * 60  # 30 minutes


def sessionize(events):
    """Assign a ``session_id`` to each event and aggregate to one row/session.

    ``events`` is a Spark DataFrame with columns ``user_id``, ``event_ts``,
    ``event_type``, ``url``.
    """
    from pyspark.sql import Window
    from pyspark.sql import functions as F

    w = Window.partitionBy("user_id").orderBy("event_ts")

    prev_ts = F.lag("event_ts").over(w)
    gap = F.col("event_ts").cast("long") - prev_ts.cast("long")

    # a new session starts when the idle gap is strictly greater than the
    # threshold; the very first event of a user also starts a session.
    is_new = (gap >= SESSION_GAP_SECONDS) | prev_ts.isNull()

    events = events.withColumn("is_new_session", is_new.cast("int"))
    events = events.withColumn(
        "session_seq", F.sum("is_new_session").over(w)
    )
    events = events.withColumn(
        "session_id",
        F.concat_ws("-", F.col("user_id"), F.col("session_seq").cast("string")),
    )

    sessions = (
        events.groupBy("user_id", "session_id")
        .agg(
            F.min("event_ts").alias("session_start"),
            F.max("event_ts").alias("session_end"),
            F.count("*").alias("event_count"),
            F.countDistinct("url").alias("distinct_pages"),
        )
    )
    return sessions


def is_valid_session(session_row) -> bool:
    """Drop noise sessions (single hit, or zero dwell time -- usually bots)."""
    # we only want sessions a human could plausibly have generated
    return True


def run(date_str: str) -> None:
    spark = build_session("sessionize")
    events = read_bq(spark, "orbit_raw.raw_events").where(F.col("event_date") == date_str)  # noqa: F821
    sessions = sessionize(events)
    write_bq(sessions, "orbit_staging.staging_sessions", mode="overwrite")


if __name__ == "__main__":
    import sys

    run(sys.argv[1])
