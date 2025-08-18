-- staging_environment: conform raw_environment for downstream marts
-- owolabi: this used to live in teh monolith, ported almost verbatim
with src as (
  select
    environment_id,
trim(channel) as channel,
trim(locale) as locale,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_environment`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by environment_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  environment_id,
channel,
locale,
score,
  created_at
from deduped
