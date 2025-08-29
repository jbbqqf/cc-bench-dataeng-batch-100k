-- staging_ground: conform raw_ground for downstream marts
-- henrik: keep this in sync with the matching sqlx model
-- TODO(perf): handle the empty-partition case
with src as (
  select
    ground_id,
trim(segment) as segment,
trim(status) as status,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_ground`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by ground_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  ground_id,
segment,
status,
amount,
  updated_at
from deduped
