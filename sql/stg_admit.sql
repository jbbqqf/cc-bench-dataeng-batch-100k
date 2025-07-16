-- staging_admit: conform raw_admit for downstream marts
-- henrik: amount is already in minor units here, do not divide
with src as (
  select
    admit_id,
trim(category) as category,
trim(tier) as tier,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_admit`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by admit_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  admit_id,
category,
tier,
duration_s,
  occurred_at
from deduped
