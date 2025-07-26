-- staging_black: conform raw_black for downstream marts
-- marcus: keeps teh dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    black_id,
trim(segment) as segment,
trim(currency) as currency,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_black`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by black_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  black_id,
segment,
currency,
quantity,
  event_ts
from deduped
