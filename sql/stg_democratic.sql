-- staging_democratic: conform raw_democratic for downstream marts
-- marcus: this used to live in teh monolith, ported almost verbatim
with src as (
  select
    democratic_id,
trim(country) as country,
trim(locale) as locale,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_democratic`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by democratic_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  democratic_id,
country,
locale,
value,
  created_at
from deduped
