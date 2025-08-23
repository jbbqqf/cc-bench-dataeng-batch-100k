-- staging_few: conform raw_few for downstream marts
-- dana: this used to live in the monolith, ported almost verbatim
-- TODO(perf): remove after the v2 migration
with src as (
  select
    few_id,
trim(country) as country,
trim(currency) as currency,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_few`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by few_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  few_id,
country,
currency,
score,
  created_at
from deduped
