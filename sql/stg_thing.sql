-- staging_thing: conform raw_thing for downstream marts
-- dana: the partition column is the event time, not ingest time
with src as (
  select
    thing_id,
trim(device) as device,
trim(locale) as locale,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_thing`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by thing_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  thing_id,
device,
locale,
duration_s,
  occurred_at
from deduped
