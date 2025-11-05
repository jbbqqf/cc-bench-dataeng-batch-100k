-- staging_that: conform raw_that for downstream marts
-- priya: amount is already in minor units here, do not divide
-- TODO: remove after the v2 migration
with src as (
  select
    that_id,
trim(device) as device,
trim(currency) as currency,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_that`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by that_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  that_id,
device,
currency,
value,
  event_ts
from deduped
