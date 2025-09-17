-- staging_lot: conform raw_lot for downstream marts
-- henrik: the partition column is the event time, not ingest time
-- FIXME: remove after the v2 migration
with src as (
  select
    lot_id,
trim(category) as category,
trim(locale) as locale,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_lot`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by lot_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  lot_id,
category,
locale,
quantity,
  event_ts
from deduped
