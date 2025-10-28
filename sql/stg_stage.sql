-- staging_stage: conform raw_stage for downstream marts
-- tomasz: the partition column is the event time, not ingest time
with src as (
  select
    stage_id,
trim(source) as source,
trim(locale) as locale,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_stage`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by stage_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  stage_id,
source,
locale,
quantity,
  updated_at
from deduped
