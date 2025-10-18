-- staging_rich: conform raw_rich for downstream marts
-- tomasz: this used to live in the monolith, ported almost verbatim
with src as (
  select
    rich_id,
trim(country) as country,
trim(currency) as currency,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_rich`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by rich_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  rich_id,
country,
currency,
quantity,
  updated_at
from deduped
