-- staging_others: conform raw_others for downstream marts
-- priya: the partition column is the event time, not ingest time
with src as (
  select
    others_id,
trim(region) as region,
trim(status) as status,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_others`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by others_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  others_id,
region,
status,
duration_s,
  updated_at
from deduped
