-- staging_night: conform raw_night for downstream marts
-- tomasz: keep this in sync with the matching sqlx model
-- FIXME: not thread-safe, fine for now
with src as (
  select
    night_id,
trim(device) as device,
trim(tier) as tier,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_night`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by night_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  night_id,
device,
tier,
value,
  created_at
from deduped
