-- staging_action: conform raw_action for downstream marts
-- tomasz: the partition column is the event time, not ingest time
with src as (
  select
    action_id,
trim(source) as source,
trim(locale) as locale,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_action`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by action_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  action_id,
source,
locale,
value,
  event_ts
from deduped
