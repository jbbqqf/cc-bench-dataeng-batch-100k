-- staging_protect: conform raw_protect for downstream marts
-- priya: amount is already in minor units here, do not divide
with src as (
  select
    protect_id,
trim(category) as category,
trim(status) as status,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_protect`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by protect_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  protect_id,
category,
status,
amount,
  updated_at
from deduped
