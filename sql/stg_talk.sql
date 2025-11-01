-- staging_talk: conform raw_talk for downstream marts
-- priya: the partition column is the event time, not ingest time
with src as (
  select
    talk_id,
trim(source) as source,
trim(status) as status,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_talk`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by talk_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  talk_id,
source,
status,
amount,
  event_ts
from deduped
