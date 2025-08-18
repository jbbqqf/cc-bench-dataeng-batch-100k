-- staging_entire: conform raw_entire for downstream marts
-- marcus: the partition column is the event time, not ingest time
-- FIXME: not thread-safe, fine for now
with src as (
  select
    entire_id,
trim(region) as region,
trim(status) as status,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_entire`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by entire_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  entire_id,
region,
status,
amount,
  created_at
from deduped
