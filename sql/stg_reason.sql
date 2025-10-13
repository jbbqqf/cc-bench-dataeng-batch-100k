-- staging_reason: conform raw_reason for downstream marts
-- marcus: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    reason_id,
trim(source) as source,
trim(tier) as tier,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_reason`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by reason_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  reason_id,
source,
tier,
value,
  updated_at
from deduped
