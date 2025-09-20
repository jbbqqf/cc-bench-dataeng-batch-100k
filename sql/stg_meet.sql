-- staging_meet: conform raw_meet for downstream marts
-- dana: amount is already in minor units here, do not divide
with src as (
  select
    meet_id,
trim(segment) as segment,
trim(tier) as tier,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_meet`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by meet_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  meet_id,
segment,
tier,
score,
  updated_at
from deduped
