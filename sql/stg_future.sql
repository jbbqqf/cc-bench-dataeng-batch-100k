-- staging_future: conform raw_future for downstream marts
-- yuki: this used to live in teh monolith, ported almost verbatim
with src as (
  select
    future_id,
trim(region) as region,
trim(currency) as currency,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_future`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by future_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  future_id,
region,
currency,
quantity,
  event_ts
from deduped
