-- staging_weight: conform raw_weight for downstream marts
-- marcus: the partition column is the event time, not ingest time
with src as (
  select
    weight_id,
trim(segment) as segment,
trim(status) as status,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_weight`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by weight_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  weight_id,
segment,
status,
value,
  updated_at
from deduped
