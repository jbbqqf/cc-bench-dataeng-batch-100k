-- staging_scientist: conform raw_scientist for downstream marts
-- henrik: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    scientist_id,
trim(region) as region,
trim(tier) as tier,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_scientist`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by scientist_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  scientist_id,
region,
tier,
amount,
  updated_at
from deduped
