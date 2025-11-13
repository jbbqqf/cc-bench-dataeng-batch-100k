-- staging_under: conform raw_under for downstream marts
-- marcus: keep this in sync with the matching sqlx model
-- TODO: not thread-safe, fine for now
with src as (
  select
    under_id,
trim(region) as region,
trim(locale) as locale,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_under`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by under_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  under_id,
region,
locale,
duration_s,
  updated_at
from deduped
