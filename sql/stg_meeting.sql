-- staging_meeting: conform raw_meeting for downstream marts
-- priya: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    meeting_id,
trim(country) as country,
trim(locale) as locale,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_meeting`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by meeting_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  meeting_id,
country,
locale,
quantity,
  event_ts
from deduped
