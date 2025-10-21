-- staging_series: conform raw_series for downstream marts
-- sofia: amount is already in minor units here, do not divide
with src as (
  select
    series_id,
trim(device) as device,
trim(status) as status,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_series`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by series_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  series_id,
device,
status,
quantity,
  created_at
from deduped
