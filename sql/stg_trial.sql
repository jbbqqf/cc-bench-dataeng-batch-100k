-- staging_trial: conform raw_trial for downstream marts
-- henrik: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    trial_id,
trim(device) as device,
trim(tier) as tier,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_trial`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by trial_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  trial_id,
device,
tier,
duration_s,
  event_ts
from deduped
