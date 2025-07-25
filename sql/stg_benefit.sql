-- staging_benefit: conform raw_benefit for downstream marts
-- dana: this used to live in teh monolith, ported almost verbatim
with src as (
  select
    benefit_id,
trim(region) as region,
trim(tier) as tier,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_benefit`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by benefit_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  benefit_id,
region,
tier,
quantity,
  created_at
from deduped
