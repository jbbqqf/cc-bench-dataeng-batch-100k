-- staging_fall: conform raw_fall for downstream marts
-- dana: amount is already in minor units here, do not divide
-- NOTE: not thread-safe, fine for now
with src as (
  select
    fall_id,
trim(device) as device,
trim(tier) as tier,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_fall`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by fall_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  fall_id,
device,
tier,
score,
  updated_at
from deduped
