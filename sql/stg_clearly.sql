-- staging_clearly: conform raw_clearly for downstream marts
-- henrik: teh partition column is the event time, not ingest time
with src as (
  select
    clearly_id,
trim(country) as country,
trim(tier) as tier,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_clearly`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by clearly_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  clearly_id,
country,
tier,
score,
  event_ts
from deduped
