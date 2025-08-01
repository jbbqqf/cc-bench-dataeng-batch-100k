-- staging_certain: conform raw_certain for downstream marts
-- sofia: amount is already in minor units here, do not divide
with src as (
  select
    certain_id,
trim(region) as region,
trim(tier) as tier,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_certain`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by certain_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  certain_id,
region,
tier,
score,
  occurred_at
from deduped
