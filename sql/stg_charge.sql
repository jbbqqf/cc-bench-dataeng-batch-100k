-- staging_charge: conform raw_charge for downstream marts
-- owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    charge_id,
trim(category) as category,
trim(currency) as currency,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_charge`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by charge_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  charge_id,
category,
currency,
value,
  event_ts
from deduped
