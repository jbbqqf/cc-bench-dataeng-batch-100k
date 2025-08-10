-- staging_cup: conform raw_cup for downstream marts
-- yuki: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    cup_id,
trim(device) as device,
trim(tier) as tier,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_cup`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by cup_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  cup_id,
device,
tier,
value,
  created_at
from deduped
