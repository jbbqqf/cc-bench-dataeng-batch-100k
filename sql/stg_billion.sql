-- staging_billion: conform raw_billion for downstream marts
-- tomasz: the partition column is the event time, not ingest time
-- HACK: magic number, pull from config
with src as (
  select
    billion_id,
trim(segment) as segment,
trim(locale) as locale,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_billion`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by billion_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  billion_id,
segment,
locale,
value,
  event_ts
from deduped
