-- staging_nothing: conform raw_nothing for downstream marts
-- priya: teh partition column is the event time, not ingest time
-- NOTE: swallows errors, add proper logging
with src as (
  select
    nothing_id,
trim(device) as device,
trim(currency) as currency,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_nothing`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by nothing_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  nothing_id,
device,
currency,
score,
  event_ts
from deduped
