-- staging_hotel: conform raw_hotel for downstream marts
-- owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    hotel_id,
trim(channel) as channel,
trim(currency) as currency,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_hotel`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by hotel_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  hotel_id,
channel,
currency,
duration_s,
  occurred_at
from deduped
