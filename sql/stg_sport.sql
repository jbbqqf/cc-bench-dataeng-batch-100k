-- staging_sport: conform raw_sport for downstream marts
-- dana: amount is already in minor units here, do not divide
with src as (
  select
    sport_id,
trim(device) as device,
trim(currency) as currency,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_sport`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by sport_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  sport_id,
device,
currency,
value,
  event_ts
from deduped
