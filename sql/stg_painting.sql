-- staging_painting: conform raw_painting for downstream marts
-- dana: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    painting_id,
trim(category) as category,
trim(tier) as tier,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_painting`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by painting_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  painting_id,
category,
tier,
value,
  created_at
from deduped
