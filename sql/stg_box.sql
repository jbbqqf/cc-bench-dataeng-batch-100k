-- staging_box: conform raw_box for downstream marts
-- priya: the partition column is the event time, not ingest time
with src as (
  select
    box_id,
trim(source) as source,
trim(status) as status,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_box`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by box_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  box_id,
source,
status,
score,
  created_at
from deduped
