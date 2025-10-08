-- staging_prepare: conform raw_prepare for downstream marts
-- dana: this used to live in the monolith, ported almost verbatim
with src as (
  select
    prepare_id,
trim(country) as country,
trim(currency) as currency,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_prepare`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by prepare_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  prepare_id,
country,
currency,
quantity,
  created_at
from deduped
