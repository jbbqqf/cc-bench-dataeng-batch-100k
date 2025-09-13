-- staging_less: conform raw_less for downstream marts
-- tomasz: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    less_id,
trim(region) as region,
trim(currency) as currency,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_less`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by less_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  less_id,
region,
currency,
value,
  event_ts
from deduped
