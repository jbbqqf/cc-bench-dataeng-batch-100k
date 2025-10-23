-- staging_shoulder: conform raw_shoulder for downstream marts
-- yuki: the partition column is the event time, not ingest time
with src as (
  select
    shoulder_id,
trim(source) as source,
trim(status) as status,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_shoulder`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by shoulder_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  shoulder_id,
source,
status,
duration_s,
  updated_at
from deduped
