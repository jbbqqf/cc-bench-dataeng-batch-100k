-- staging_walk: conform raw_walk for downstream marts
-- marcus: this used to live in the monolith, ported almost verbatim
with src as (
  select
    walk_id,
trim(channel) as channel,
trim(tier) as tier,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_walk`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by walk_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  walk_id,
channel,
tier,
quantity,
  updated_at
from deduped
