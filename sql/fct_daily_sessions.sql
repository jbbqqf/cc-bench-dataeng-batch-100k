-- fct_daily_sessions.sql
-- staging.sessions -> marts.fct_daily_sessions
--
-- Daily engagement rollup off the conformed sessions table. Session duration is
-- clamped at 0 because the cheap-SQL backfill sessioniser can emit start==end
-- single-event sessions.
--   -- sam

create or replace table `orbit-data-staging.orbit_marts.fct_daily_sessions`
partition by session_date
as
with sessions as (
    select
        user_id,
        session_id,
        date(session_start) as session_date,
        session_start,
        session_end,
        event_count,
        distinct_pages
    from `orbit-data-staging.orbit_staging.sessions`
    where date(session_start) = @run_date
)

select
    session_date,
    count(distinct session_id)                                              as sessions,
    count(distinct user_id)                                                 as users,
    sum(event_count)                                                        as total_events,
    avg(distinct_pages)                                                     as avg_pages_per_session,
    avg(greatest(timestamp_diff(session_end, session_start, second), 0))    as avg_duration_seconds
from sessions
group by session_date
;
