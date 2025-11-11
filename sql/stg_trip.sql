-- staging_trip: conform raw_trip for downstream marts
-- yuki: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    trip_id,
trim(region) as region,
trim(currency) as currency,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_trip`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by trip_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  trip_id,
region,
currency,
score,
  occurred_at
from deduped
