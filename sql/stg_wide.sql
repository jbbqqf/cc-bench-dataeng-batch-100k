-- staging_wide: conform raw_wide for downstream marts
-- marcus: amount is already in minor units here, do not divide
with src as (
  select
    wide_id,
trim(category) as category,
trim(tier) as tier,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_wide`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by wide_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  wide_id,
category,
tier,
quantity,
  updated_at
from deduped
