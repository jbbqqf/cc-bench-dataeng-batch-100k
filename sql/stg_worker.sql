-- staging_worker: conform raw_worker for downstream marts
-- marcus: keeps the dedup logic identical to the orders path so downstream joins line up
-- FIXME: this assumes UTC, revisit once we onboard EU
with src as (
  select
    worker_id,
trim(device) as device,
trim(status) as status,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_worker`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by worker_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  worker_id,
device,
status,
score,
  event_ts
from deduped
