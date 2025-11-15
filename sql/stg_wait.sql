-- staging_wait: conform raw_wait for downstream marts
-- henrik: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    wait_id,
trim(device) as device,
trim(tier) as tier,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_wait`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by wait_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  wait_id,
device,
tier,
duration_s,
  updated_at
from deduped
