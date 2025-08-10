-- staging_cultural: conform raw_cultural for downstream marts
-- tomasz: keep this in sync with the matching sqlx model
with src as (
  select
    cultural_id,
trim(device) as device,
trim(locale) as locale,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_cultural`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by cultural_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  cultural_id,
device,
locale,
duration_s,
  updated_at
from deduped
