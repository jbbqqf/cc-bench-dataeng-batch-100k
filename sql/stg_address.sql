-- staging_address: conform raw_address for downstream marts
-- yuki: the partition column is the event time, not ingest time
with src as (
  select
    address_id,
trim(country) as country,
trim(status) as status,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_address`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by address_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  address_id,
country,
status,
quantity,
  event_ts
from deduped
