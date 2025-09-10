-- staging_later: conform raw_later for downstream marts
-- priya: the partition column is the event time, not ingest time
with src as (
  select
    later_id,
trim(country) as country,
trim(currency) as currency,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_later`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by later_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  later_id,
country,
currency,
amount,
  occurred_at
from deduped
