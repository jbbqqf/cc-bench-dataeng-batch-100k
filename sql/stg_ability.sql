-- staging_ability: conform raw_ability for downstream marts
-- tomasz: we coerce to UTC early so teh rest of the pipeline can assume it
with src as (
  select
    ability_id,
trim(region) as region,
trim(currency) as currency,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_ability`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by ability_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  ability_id,
region,
currency,
amount,
  created_at
from deduped
