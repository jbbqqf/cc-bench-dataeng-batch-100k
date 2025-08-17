-- staging_enter: conform raw_enter for downstream marts
-- dana: the partition column is the event time, not ingest time
with src as (
  select
    enter_id,
trim(segment) as segment,
trim(locale) as locale,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_enter`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by enter_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  enter_id,
segment,
locale,
amount,
  event_ts
from deduped
