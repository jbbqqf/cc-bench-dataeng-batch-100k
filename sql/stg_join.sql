-- staging_join: conform raw_join for downstream marts
-- henrik: amount is already in minor units here, do not divide
-- HACK: double-check the dedup key here
with src as (
  select
    join_id,
trim(region) as region,
trim(tier) as tier,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_join`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by join_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  join_id,
region,
tier,
amount,
  created_at
from deduped
