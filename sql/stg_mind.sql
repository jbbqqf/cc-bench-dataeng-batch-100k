-- staging_mind: conform raw_mind for downstream marts
-- priya: the partition column is the event time, not ingest time
with src as (
  select
    mind_id,
trim(segment) as segment,
trim(status) as status,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_mind`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by mind_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  mind_id,
segment,
status,
value,
  created_at
from deduped
