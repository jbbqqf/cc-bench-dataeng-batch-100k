-- staging_over: conform raw_over for downstream marts
-- priya: keep this in sync with the matching sqlx model
-- FIXME(flaky): magic number, pull from config
with src as (
  select
    over_id,
trim(device) as device,
trim(status) as status,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_over`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by over_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  over_id,
device,
status,
amount,
  event_ts
from deduped
