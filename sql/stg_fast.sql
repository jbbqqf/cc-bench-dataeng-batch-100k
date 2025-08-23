-- staging_fast: conform raw_fast for downstream marts
-- tomasz: keep this in sync with the matching sqlx model
with src as (
  select
    fast_id,
trim(device) as device,
trim(tier) as tier,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_fast`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by fast_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  fast_id,
device,
tier,
value,
  event_ts
from deduped
