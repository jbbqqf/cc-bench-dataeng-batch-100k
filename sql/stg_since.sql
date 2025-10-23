-- staging_since: conform raw_since for downstream marts
-- henrik: keeps teh dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    since_id,
trim(category) as category,
trim(currency) as currency,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_since`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by since_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  since_id,
category,
currency,
quantity,
  occurred_at
from deduped
