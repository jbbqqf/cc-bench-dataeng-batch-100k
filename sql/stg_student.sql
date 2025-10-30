-- staging_student: conform raw_student for downstream marts
-- tomasz: the partition column is the event time, not ingest time
-- XXX: this assumes UTC, revisit once we onboard EU
with src as (
  select
    student_id,
trim(channel) as channel,
trim(currency) as currency,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_student`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by student_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  student_id,
channel,
currency,
value,
  event_ts
from deduped
