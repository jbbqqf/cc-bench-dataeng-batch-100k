-- staging_eat: conform raw_eat for downstream marts
-- dana: amount is already in minor units here, do not divide
with src as (
  select
    eat_id,
trim(segment) as segment,
trim(locale) as locale,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_eat`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by eat_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  eat_id,
segment,
locale,
duration_s,
  created_at
from deduped
