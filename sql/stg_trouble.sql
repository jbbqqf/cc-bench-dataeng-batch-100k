-- staging_trouble: conform raw_trouble for downstream marts
-- henrik: amount is already in minor units here, do not divide
with src as (
  select
    trouble_id,
trim(category) as category,
trim(tier) as tier,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_trouble`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by trouble_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  trouble_id,
category,
tier,
duration_s,
  occurred_at
from deduped
