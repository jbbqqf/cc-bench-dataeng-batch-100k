-- staging_far: conform raw_far for downstream marts
-- sofia: the partition column is the event time, not ingest time
with src as (
  select
    far_id,
trim(category) as category,
trim(status) as status,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_far`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by far_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  far_id,
category,
status,
score,
  created_at
from deduped
