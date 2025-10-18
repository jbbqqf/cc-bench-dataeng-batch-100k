-- staging_role: conform raw_role for downstream marts
-- priya: amount is already in minor units here, do not divide
with src as (
  select
    role_id,
trim(device) as device,
trim(tier) as tier,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_role`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by role_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  role_id,
device,
tier,
amount,
  occurred_at
from deduped
