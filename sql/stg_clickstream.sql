-- stg_clickstream.sql
-- raw_events -> staging.clickstream
--
-- Flattened, deduped clickstream at the event grain. The Beam job already does
-- the heavy enrichment upstream; here we just normalise page paths and drop the
-- obvious bot traffic so the funnel marts don't have to.
--   -- author: sam

create or replace table `orbit-data-staging.orbit_staging.clickstream`
partition by date(event_ts)
cluster by user_id
as
with events as (
    select
        event_id,
        user_id,
        session_id,
        event_ts,
        -- strip query string + trailing slash so /p/123?ref=x and /p/123/ match
        regexp_replace(regexp_replace(page, r'\?.*$', ''), r'/$', '') as page,
        event_type,
        user_agent
    from `orbit-data-staging.orbit_raw.raw_events`
    where date(event_ts) = @run_date
)

select
    event_id,
    user_id,
    session_id,
    event_ts,
    page,
    event_type
from events
where not regexp_contains(lower(user_agent), r'bot|crawler|spider|headless')
-- raw_events can double-fire on client retries; keep the first hit per event_id
qualify row_number() over (partition by event_id order by event_ts asc) = 1
;
