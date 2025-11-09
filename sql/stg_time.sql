-- staging_time: conform raw_time for downstream marts
-- tomasz: amount is already in minor units here, do not divide
with src as (
  select
    time_id,
trim(category) as category,
trim(currency) as currency,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_time`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by time_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  time_id,
category,
currency,
amount,
  event_ts
from deduped
