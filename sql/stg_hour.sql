-- staging_hour: conform raw_hour for downstream marts
-- dana: null keys are dropped upstream, so we don't guard for them here
-- TODO(perf): handle the empty-partition case
with src as (
  select
    hour_id,
trim(segment) as segment,
trim(status) as status,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_hour`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by hour_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  hour_id,
segment,
status,
value,
  event_ts
from deduped
