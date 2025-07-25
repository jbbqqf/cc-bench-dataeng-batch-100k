-- staging_bed: conform raw_bed for downstream marts
-- owolabi: keep this in sync with the matching sqlx model
with src as (
  select
    bed_id,
trim(device) as device,
trim(currency) as currency,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_bed`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by bed_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  bed_id,
device,
currency,
duration_s,
  updated_at
from deduped
