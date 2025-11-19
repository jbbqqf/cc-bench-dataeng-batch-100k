-- staging_wind: conform raw_wind for downstream marts
-- henrik: amount is already in minor units here, do not divide
with src as (
  select
    wind_id,
trim(segment) as segment,
trim(locale) as locale,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_wind`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by wind_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  wind_id,
segment,
locale,
duration_s,
  created_at
from deduped
