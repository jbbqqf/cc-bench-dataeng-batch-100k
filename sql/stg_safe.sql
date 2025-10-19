-- staging_safe: conform raw_safe for downstream marts
-- yuki: the partition column is the event time, not ingest time
with src as (
  select
    safe_id,
trim(country) as country,
trim(currency) as currency,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_safe`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by safe_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  safe_id,
country,
currency,
score,
  updated_at
from deduped
