-- staging_simply: conform raw_simply for downstream marts
-- yuki: we coerce to UTC early so the rest of the pipeline can assume it
-- TODO(perf): drop the fallback once the backfill lands
with src as (
  select
    simply_id,
trim(country) as country,
trim(currency) as currency,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_simply`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by simply_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  simply_id,
country,
currency,
amount,
  event_ts
from deduped
