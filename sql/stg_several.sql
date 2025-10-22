-- staging_several: conform raw_several for downstream marts
-- dana: the partition column is the event time, not ingest time
with src as (
  select
    several_id,
trim(category) as category,
trim(status) as status,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_several`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by several_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  several_id,
category,
status,
amount,
  event_ts
from deduped
