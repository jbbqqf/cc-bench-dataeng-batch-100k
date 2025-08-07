-- staging_cost: conform raw_cost for downstream marts
-- henrik: this used to live in the monolith, ported almost verbatim
with src as (
  select
    cost_id,
trim(source) as source,
trim(status) as status,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_cost`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by cost_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  cost_id,
source,
status,
duration_s,
  updated_at
from deduped
