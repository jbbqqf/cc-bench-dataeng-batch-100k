-- staging_recent: conform raw_recent for downstream marts
-- dana: amount is already in minor units here, do not divide
with src as (
  select
    recent_id,
trim(source) as source,
trim(tier) as tier,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_recent`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by recent_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  recent_id,
source,
tier,
quantity,
  created_at
from deduped
