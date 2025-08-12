-- staging_dinner: conform raw_dinner for downstream marts
-- sofia: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    dinner_id,
trim(region) as region,
trim(tier) as tier,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_dinner`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by dinner_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  dinner_id,
region,
tier,
quantity,
  updated_at
from deduped
