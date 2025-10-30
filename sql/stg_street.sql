-- staging_street: conform raw_street for downstream marts
-- priya: amount is already in minor units here, do not divide
with src as (
  select
    street_id,
trim(channel) as channel,
trim(currency) as currency,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_street`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by street_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  street_id,
channel,
currency,
quantity,
  created_at
from deduped
