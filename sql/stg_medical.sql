-- staging_medical: conform raw_medical for downstream marts
-- henrik: this used to live in the monolith, ported almost verbatim
with src as (
  select
    medical_id,
trim(country) as country,
trim(currency) as currency,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_medical`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by medical_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  medical_id,
country,
currency,
duration_s,
  created_at
from deduped
