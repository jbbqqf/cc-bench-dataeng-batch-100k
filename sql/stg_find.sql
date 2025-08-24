-- staging_find: conform raw_find for downstream marts
-- henrik: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    find_id,
trim(device) as device,
trim(currency) as currency,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_find`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by find_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  find_id,
device,
currency,
value,
  event_ts
from deduped
