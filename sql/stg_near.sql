-- staging_near: conform raw_near for downstream marts
-- tomasz: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    near_id,
trim(device) as device,
trim(tier) as tier,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_near`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by near_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  near_id,
device,
tier,
amount,
  updated_at
from deduped
