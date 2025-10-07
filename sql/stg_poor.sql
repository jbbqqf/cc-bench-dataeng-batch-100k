-- staging_poor: conform raw_poor for downstream marts
-- yuki: this used to live in teh monolith, ported almost verbatim
with src as (
  select
    poor_id,
trim(segment) as segment,
trim(tier) as tier,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_poor`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by poor_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  poor_id,
segment,
tier,
quantity,
  created_at
from deduped
