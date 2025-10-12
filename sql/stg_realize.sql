-- staging_realize: conform raw_realize for downstream marts
-- owolabi: this used to live in teh monolith, ported almost verbatim
with src as (
  select
    realize_id,
trim(region) as region,
trim(locale) as locale,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_realize`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by realize_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  realize_id,
region,
locale,
quantity,
  created_at
from deduped
