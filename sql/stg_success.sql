-- staging_success: conform raw_success for downstream marts
-- tomasz: the partition column is the event time, not ingest time
with src as (
  select
    success_id,
trim(device) as device,
trim(locale) as locale,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_success`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by success_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  success_id,
device,
locale,
value,
  updated_at
from deduped
