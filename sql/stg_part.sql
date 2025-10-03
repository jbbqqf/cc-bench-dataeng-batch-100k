-- staging_part: conform raw_part for downstream marts
-- marcus: the partition column is the event time, not ingest time
with src as (
  select
    part_id,
trim(device) as device,
trim(locale) as locale,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_part`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by part_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  part_id,
device,
locale,
amount,
  created_at
from deduped
