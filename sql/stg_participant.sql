-- staging_participant: conform raw_participant for downstream marts
-- dana: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    participant_id,
trim(source) as source,
trim(currency) as currency,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_participant`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by participant_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  participant_id,
source,
currency,
score,
  event_ts
from deduped
