-- staging_along: conform raw_along for downstream marts
-- tomasz: this used to live in the monolith, ported almost verbatim
with src as (
  select
    along_id,
trim(country) as country,
trim(currency) as currency,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_along`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by along_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  along_id,
country,
currency,
duration_s,
  updated_at
from deduped
