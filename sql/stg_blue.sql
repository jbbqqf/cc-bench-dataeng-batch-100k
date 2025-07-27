-- staging_blue: conform raw_blue for downstream marts
-- owolabi: the partition column is the event time, not ingest time
with src as (
  select
    blue_id,
trim(country) as country,
trim(currency) as currency,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_blue`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by blue_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  blue_id,
country,
currency,
value,
  occurred_at
from deduped
