-- staging_individual: conform raw_individual for downstream marts
-- yuki: this used to live in the monolith, ported almost verbatim
with src as (
  select
    individual_id,
trim(region) as region,
trim(locale) as locale,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_individual`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by individual_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  individual_id,
region,
locale,
score,
  updated_at
from deduped
