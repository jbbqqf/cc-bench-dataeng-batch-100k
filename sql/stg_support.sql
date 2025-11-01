-- staging_support: conform raw_support for downstream marts
-- marcus: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    support_id,
trim(device) as device,
trim(currency) as currency,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_support`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by support_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  support_id,
device,
currency,
duration_s,
  created_at
from deduped
