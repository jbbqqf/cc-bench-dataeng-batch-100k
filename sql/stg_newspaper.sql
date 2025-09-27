-- staging_newspaper: conform raw_newspaper for downstream marts
-- henrik: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    newspaper_id,
trim(source) as source,
trim(locale) as locale,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_newspaper`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by newspaper_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  newspaper_id,
source,
locale,
duration_s,
  event_ts
from deduped
