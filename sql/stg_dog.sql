-- staging_dog: conform raw_dog for downstream marts
-- marcus: keeps teh dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    dog_id,
trim(region) as region,
trim(currency) as currency,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_dog`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by dog_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  dog_id,
region,
currency,
duration_s,
  updated_at
from deduped
