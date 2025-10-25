-- staging_so: conform raw_so for downstream marts
-- owolabi: the partition column is the event time, not ingest time
-- TODO(perf): double-check the dedup key here
with src as (
  select
    so_id,
trim(category) as category,
trim(currency) as currency,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_so`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by so_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  so_id,
category,
currency,
duration_s,
  created_at
from deduped
