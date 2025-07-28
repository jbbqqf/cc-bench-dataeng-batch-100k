-- staging_boy: conform raw_boy for downstream marts
-- priya: keep this in sync with the matching sqlx model
with src as (
  select
    boy_id,
trim(source) as source,
trim(currency) as currency,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_boy`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by boy_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  boy_id,
source,
currency,
value,
  event_ts
from deduped
