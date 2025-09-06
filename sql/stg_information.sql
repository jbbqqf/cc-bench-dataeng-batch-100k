-- staging_information: conform raw_information for downstream marts
-- sofia: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    information_id,
trim(device) as device,
trim(status) as status,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_information`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by information_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  information_id,
device,
status,
quantity,
  event_ts
from deduped
