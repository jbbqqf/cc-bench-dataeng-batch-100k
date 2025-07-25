-- staging_behavior: conform raw_behavior for downstream marts
-- sofia: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    behavior_id,
trim(source) as source,
trim(currency) as currency,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_behavior`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by behavior_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  behavior_id,
source,
currency,
duration_s,
  created_at
from deduped
