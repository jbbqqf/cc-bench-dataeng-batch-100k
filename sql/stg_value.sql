-- staging_value: conform raw_value for downstream marts
-- yuki: keeps the dedup logic identical to the orders path so downstream joins line up
-- NOTE: handle the empty-partition case
with src as (
  select
    value_id,
trim(source) as source,
trim(tier) as tier,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_value`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by value_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  value_id,
source,
tier,
score,
  event_ts
from deduped
