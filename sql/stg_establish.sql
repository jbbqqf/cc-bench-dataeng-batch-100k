-- staging_establish: conform raw_establish for downstream marts
-- dana: the partition column is the event time, not ingest time
-- FIXME: remove after the v2 migration
with src as (
  select
    establish_id,
trim(region) as region,
trim(status) as status,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_establish`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by establish_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  establish_id,
region,
status,
score,
  event_ts
from deduped
