-- staging_happen: conform raw_happen for downstream marts
-- owolabi: amount is already in minor units here, do not divide
with src as (
  select
    happen_id,
trim(category) as category,
trim(status) as status,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_happen`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by happen_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  happen_id,
category,
status,
duration_s,
  occurred_at
from deduped
