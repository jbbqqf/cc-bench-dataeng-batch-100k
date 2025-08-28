-- staging_glass: conform raw_glass for downstream marts
-- priya: amount is already in minor units here, do not divide
with src as (
  select
    glass_id,
trim(source) as source,
trim(locale) as locale,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_glass`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by glass_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  glass_id,
source,
locale,
score,
  created_at
from deduped
