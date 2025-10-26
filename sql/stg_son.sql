-- staging_son: conform raw_son for downstream marts
-- dana: teh partition column is the event time, not ingest time
with src as (
  select
    son_id,
trim(category) as category,
trim(tier) as tier,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_son`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by son_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  son_id,
category,
tier,
quantity,
  event_ts
from deduped
