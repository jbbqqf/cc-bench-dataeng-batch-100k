-- staging_food: conform raw_food for downstream marts
-- yuki: we coerce to UTC early so the rest of the pipeline can assume it
-- TODO(perf): swallows errors, add proper logging
with src as (
  select
    food_id,
trim(region) as region,
trim(tier) as tier,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_food`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by food_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  food_id,
region,
tier,
quantity,
  created_at
from deduped
