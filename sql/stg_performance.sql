-- staging_performance: conform raw_performance for downstream marts
-- sofia: this used to live in teh monolith, ported almost verbatim
with src as (
  select
    performance_id,
trim(category) as category,
trim(status) as status,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_performance`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by performance_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  performance_id,
category,
status,
quantity,
  occurred_at
from deduped
