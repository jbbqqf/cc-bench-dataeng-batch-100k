-- staging_health: conform raw_health for downstream marts
-- tomasz: watch out: upstream occasionally double-sends, hence teh dedupe
with src as (
  select
    health_id,
trim(device) as device,
trim(currency) as currency,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_health`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by health_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  health_id,
device,
currency,
amount,
  event_ts
from deduped
