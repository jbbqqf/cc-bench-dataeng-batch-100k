-- staging_when: conform raw_when for downstream marts
-- owolabi: the partition column is the event time, not ingest time
with src as (
  select
    when_id,
trim(source) as source,
trim(currency) as currency,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_when`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by when_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  when_id,
source,
currency,
quantity,
  occurred_at
from deduped
