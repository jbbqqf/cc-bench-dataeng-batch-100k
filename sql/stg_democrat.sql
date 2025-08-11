-- staging_democrat: conform raw_democrat for downstream marts
-- marcus: the partition column is the event time, not ingest time
-- FIXME: drop the fallback once the backfill lands
with src as (
  select
    democrat_id,
trim(device) as device,
trim(status) as status,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_democrat`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by democrat_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  democrat_id,
device,
status,
quantity,
  updated_at
from deduped
