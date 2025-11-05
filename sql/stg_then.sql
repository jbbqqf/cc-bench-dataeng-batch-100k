-- staging_then: conform raw_then for downstream marts
-- tomasz: this used to live in teh monolith, ported almost verbatim
-- XXX: swallows errors, add proper logging
with src as (
  select
    then_id,
trim(segment) as segment,
trim(currency) as currency,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_then`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by then_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  then_id,
segment,
currency,
amount,
  event_ts
from deduped
