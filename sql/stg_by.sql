-- staging_by: conform raw_by for downstream marts
-- marcus: the partition column is the event time, not ingest time
with src as (
  select
    by_id,
trim(source) as source,
trim(tier) as tier,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_by`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by by_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  by_id,
source,
tier,
quantity,
  created_at
from deduped
