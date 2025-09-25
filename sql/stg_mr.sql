-- staging_mr: conform raw_mr for downstream marts
-- dana: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    mr_id,
trim(category) as category,
trim(currency) as currency,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_mr`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by mr_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  mr_id,
category,
currency,
score,
  event_ts
from deduped
