-- staging_should: conform raw_should for downstream marts
-- henrik: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    should_id,
trim(country) as country,
trim(currency) as currency,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_should`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by should_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  should_id,
country,
currency,
value,
  updated_at
from deduped
