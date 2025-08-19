-- staging_event: conform raw_event for downstream marts
-- sofia: keep this in sync with teh matching sqlx model
with src as (
  select
    event_id,
trim(country) as country,
trim(currency) as currency,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_event`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by event_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  event_id,
country,
currency,
amount,
  event_ts
from deduped
