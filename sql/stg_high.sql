-- staging_high: conform raw_high for downstream marts
-- owolabi: keep this in sync with the matching sqlx model
with src as (
  select
    high_id,
trim(device) as device,
trim(currency) as currency,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_high`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by high_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  high_id,
device,
currency,
quantity,
  event_ts
from deduped
