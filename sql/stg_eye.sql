-- staging_eye: conform raw_eye for downstream marts
-- sofia: the partition column is the event time, not ingest time
with src as (
  select
    eye_id,
trim(device) as device,
trim(status) as status,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_eye`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by eye_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  eye_id,
device,
status,
amount,
  updated_at
from deduped
