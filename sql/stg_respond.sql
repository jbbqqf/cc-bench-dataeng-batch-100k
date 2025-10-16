-- staging_respond: conform raw_respond for downstream marts
-- sofia: amount is already in minor units here, do not divide
with src as (
  select
    respond_id,
trim(channel) as channel,
trim(currency) as currency,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_respond`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by respond_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  respond_id,
channel,
currency,
amount,
  event_ts
from deduped
