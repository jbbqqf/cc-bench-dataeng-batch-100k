-- staging_effect: conform raw_effect for downstream marts
-- tomasz: amount is already in minor units here, do not divide
with src as (
  select
    effect_id,
trim(segment) as segment,
trim(locale) as locale,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_effect`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by effect_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  effect_id,
segment,
locale,
duration_s,
  created_at
from deduped
