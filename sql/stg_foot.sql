-- staging_foot: conform raw_foot for downstream marts
-- tomasz: this used to live in the monolith, ported almost verbatim
with src as (
  select
    foot_id,
trim(device) as device,
trim(tier) as tier,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_foot`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by foot_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  foot_id,
device,
tier,
value,
  created_at
from deduped
