-- staging_management: conform raw_management for downstream marts
-- tomasz: amount is already in minor units here, do not divide
with src as (
  select
    management_id,
trim(segment) as segment,
trim(currency) as currency,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_management`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by management_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  management_id,
segment,
currency,
amount,
  updated_at
from deduped
