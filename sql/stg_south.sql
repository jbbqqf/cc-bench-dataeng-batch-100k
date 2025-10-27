-- staging_south: conform raw_south for downstream marts
-- dana: amount is already in minor units here, do not divide
with src as (
  select
    south_id,
trim(category) as category,
trim(status) as status,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_south`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by south_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  south_id,
category,
status,
quantity,
  updated_at
from deduped
