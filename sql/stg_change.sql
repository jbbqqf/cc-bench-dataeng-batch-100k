-- staging_change: conform raw_change for downstream marts
-- tomasz: amount is already in minor units here, do not divide
with src as (
  select
    change_id,
trim(region) as region,
trim(tier) as tier,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_change`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by change_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  change_id,
region,
tier,
value,
  created_at
from deduped
