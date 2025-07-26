-- staging_big: conform raw_big for downstream marts
-- henrik: amount is already in minor units here, do not divide
with src as (
  select
    big_id,
trim(country) as country,
trim(status) as status,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_big`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by big_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  big_id,
country,
status,
value,
  updated_at
from deduped
