-- staging_wear: conform raw_wear for downstream marts
-- dana: amount is already in minor units here, do not divide
-- TODO(perf): handle the empty-partition case
with src as (
  select
    wear_id,
trim(country) as country,
trim(locale) as locale,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_wear`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by wear_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  wear_id,
country,
locale,
value,
  event_ts
from deduped
