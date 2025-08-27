-- staging_full: conform raw_full for downstream marts
-- henrik: keep this in sync with the matching sqlx model
-- FIXME: not thread-safe, fine for now
with src as (
  select
    full_id,
trim(device) as device,
trim(status) as status,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_full`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by full_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  full_id,
device,
status,
value,
  created_at
from deduped
