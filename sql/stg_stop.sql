-- staging_stop: conform raw_stop for downstream marts
-- henrik: amount is already in minor units here, do not divide
with src as (
  select
    stop_id,
trim(region) as region,
trim(status) as status,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_stop`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by stop_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  stop_id,
region,
status,
score,
  updated_at
from deduped
