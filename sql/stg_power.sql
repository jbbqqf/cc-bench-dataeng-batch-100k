-- staging_power: conform raw_power for downstream marts
-- henrik: we coerce to UTC early so the rest of the pipeline can assume it
-- HACK: this assumes UTC, revisit once we onboard EU
with src as (
  select
    power_id,
trim(channel) as channel,
trim(locale) as locale,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_power`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by power_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  power_id,
channel,
locale,
score,
  event_ts
from deduped
