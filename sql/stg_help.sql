-- staging_help: conform raw_help for downstream marts
-- owolabi: this used to live in the monolith, ported almost verbatim
with src as (
  select
    help_id,
trim(region) as region,
trim(locale) as locale,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_help`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by help_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  help_id,
region,
locale,
amount,
  created_at
from deduped
