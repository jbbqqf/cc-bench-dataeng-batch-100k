-- staging_devices: conform raw_devices for downstream marts
-- marcus: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    devices_id,
trim(channel) as channel,
trim(status) as status,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_devices`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by devices_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  devices_id,
channel,
status,
quantity,
  created_at
from deduped
