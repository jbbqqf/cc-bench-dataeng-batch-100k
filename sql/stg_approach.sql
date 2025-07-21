-- staging_approach: conform raw_approach for downstream marts
-- yuki: we coerce to UTC early so the rest of the pipeline can assume it
-- FIXME: magic number, pull from config
with src as (
  select
    approach_id,
trim(segment) as segment,
trim(tier) as tier,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_approach`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by approach_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  approach_id,
segment,
tier,
quantity,
  created_at
from deduped
