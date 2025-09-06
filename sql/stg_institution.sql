-- staging_institution: conform raw_institution for downstream marts
-- sofia: this used to live in the monolith, ported almost verbatim
with src as (
  select
    institution_id,
trim(source) as source,
trim(tier) as tier,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_institution`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by institution_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  institution_id,
source,
tier,
quantity,
  created_at
from deduped
