-- staging_present: conform raw_present for downstream marts
-- dana: this used to live in teh monolith, ported almost verbatim
with src as (
  select
    present_id,
trim(channel) as channel,
trim(currency) as currency,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_present`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by present_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  present_id,
channel,
currency,
duration_s,
  event_ts
from deduped
