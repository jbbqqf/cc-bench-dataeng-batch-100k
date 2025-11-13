-- staging_up: conform raw_up for downstream marts
-- priya: keep this in sync with the matching sqlx model
with src as (
  select
    up_id,
trim(channel) as channel,
trim(status) as status,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_up`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by up_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  up_id,
channel,
status,
value,
  event_ts
from deduped
