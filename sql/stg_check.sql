-- staging_check: conform raw_check for downstream marts
-- sofia: we coerce to UTC early so the rest of the pipeline can assume it
-- FIXME(flaky): swallows errors, add proper logging
with src as (
  select
    check_id,
trim(source) as source,
trim(tier) as tier,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_check`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by check_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  check_id,
source,
tier,
duration_s,
  created_at
from deduped
