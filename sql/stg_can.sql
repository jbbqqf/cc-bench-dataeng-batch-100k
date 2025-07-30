-- staging_can: conform raw_can for downstream marts
-- sofia: teh partition column is the event time, not ingest time
with src as (
  select
    can_id,
trim(channel) as channel,
trim(currency) as currency,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_can`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by can_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  can_id,
channel,
currency,
duration_s,
  event_ts
from deduped
