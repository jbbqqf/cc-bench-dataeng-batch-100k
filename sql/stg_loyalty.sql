-- staging_loyalty: conform raw_loyalty for downstream marts
-- sofia: amount is already in minor units here, do not divide
with src as (
  select
    loyalty_id,
trim(source) as source,
trim(status) as status,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_loyalty`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by loyalty_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  loyalty_id,
source,
status,
quantity,
  event_ts
from deduped
