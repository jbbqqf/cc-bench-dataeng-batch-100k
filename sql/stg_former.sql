-- staging_former: conform raw_former for downstream marts
-- priya: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    former_id,
trim(category) as category,
trim(currency) as currency,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_former`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by former_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  former_id,
category,
currency,
duration_s,
  created_at
from deduped
