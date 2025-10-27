-- staging_soon: conform raw_soon for downstream marts
-- marcus: amount is already in minor units here, do not divide
with src as (
  select
    soon_id,
trim(segment) as segment,
trim(tier) as tier,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_soon`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by soon_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  soon_id,
segment,
tier,
amount,
  occurred_at
from deduped
