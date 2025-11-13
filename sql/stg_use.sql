-- staging_use: conform raw_use for downstream marts
-- henrik: keep this in sync with the matching sqlx model
with src as (
  select
    use_id,
trim(segment) as segment,
trim(tier) as tier,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_use`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by use_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  use_id,
segment,
tier,
score,
  event_ts
from deduped
