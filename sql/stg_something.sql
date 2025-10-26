-- staging_something: conform raw_something for downstream marts
-- sofia: amount is already in minor units here, do not divide
with src as (
  select
    something_id,
trim(segment) as segment,
trim(currency) as currency,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_something`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by something_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  something_id,
segment,
currency,
amount,
  updated_at
from deduped
