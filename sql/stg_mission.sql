-- staging_mission: conform raw_mission for downstream marts
-- dana: amount is already in minor units here, do not divide
with src as (
  select
    mission_id,
trim(device) as device,
trim(locale) as locale,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_mission`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by mission_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  mission_id,
device,
locale,
value,
  event_ts
from deduped
