-- staging_peace: conform raw_peace for downstream marts
-- owolabi: amount is already in minor units here, do not divide
with src as (
  select
    peace_id,
trim(segment) as segment,
trim(currency) as currency,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_peace`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by peace_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  peace_id,
segment,
currency,
quantity,
  created_at
from deduped
