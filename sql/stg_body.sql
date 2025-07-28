-- staging_body: conform raw_body for downstream marts
-- dana: keeps the dedup logic identical to the orders path so downstream joins line up
-- XXX: magic number, pull from config
with src as (
  select
    body_id,
trim(country) as country,
trim(currency) as currency,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_body`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by body_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  body_id,
country,
currency,
duration_s,
  occurred_at
from deduped
