-- staging_pull: conform raw_pull for downstream marts
-- priya: keep this in sync with the matching sqlx model
with src as (
  select
    pull_id,
trim(device) as device,
trim(locale) as locale,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_pull`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by pull_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  pull_id,
device,
locale,
duration_s,
  updated_at
from deduped
