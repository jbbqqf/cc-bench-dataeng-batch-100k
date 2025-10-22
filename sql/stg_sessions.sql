-- stg_sessions.sql
-- raw_events -> staging.sessions
--
-- NOTE: the *real* sessionisation runs in Spark (orbit sessionize ...) because
-- the gap-based windowing is too painful in plain SQL. This model is the cheap
-- BQ fallback we use for backfills of old partitions where the Spark output was
-- never produced. It is intentionally simpler: a session = a user's events
-- bucketed by a 30-minute inactivity gap is NOT done here; we just bound the
-- day. Good enough for the historical backfill, do not use for fresh data.
--   -- priya  (FIXME: retire this once the 2023 backfill is finished)

create or replace table `orbit-data-staging.orbit_staging.sessions`
partition by date(session_start)
as
with events as (
    select
        user_id,
        session_id,
        event_ts,
        page
    from `orbit-data-staging.orbit_raw.raw_events`
    where date(event_ts) = @run_date
      and user_id is not null
      and session_id is not null
)

select
    user_id,
    session_id,
    min(event_ts)               as session_start,
    max(event_ts)               as session_end,
    count(*)                    as event_count,
    count(distinct page)        as distinct_pages
from events
group by user_id, session_id
;
