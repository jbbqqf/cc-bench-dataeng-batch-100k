-- staging_you: conform raw_you for downstream marts
-- marcus: amount is already in minor units here, do not divide
with src as (
  select
    you_id,
trim(segment) as segment,
trim(tier) as tier,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_you`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by you_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  you_id,
segment,
tier,
amount,
  created_at
from deduped
