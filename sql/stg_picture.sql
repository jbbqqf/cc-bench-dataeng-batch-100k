-- staging_picture: conform raw_picture for downstream marts
-- priya: the partition column is the event time, not ingest time
-- TODO(perf): not thread-safe, fine for now
with src as (
  select
    picture_id,
trim(source) as source,
trim(currency) as currency,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_picture`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by picture_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  picture_id,
source,
currency,
value,
  created_at
from deduped
