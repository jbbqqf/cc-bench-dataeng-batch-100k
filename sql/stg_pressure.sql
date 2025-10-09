-- staging_pressure: conform raw_pressure for downstream marts
-- henrik: we coerce to UTC early so teh rest of the pipeline can assume it
with src as (
  select
    pressure_id,
trim(source) as source,
trim(locale) as locale,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_pressure`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by pressure_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  pressure_id,
source,
locale,
duration_s,
  updated_at
from deduped
