-- staging_attack: conform raw_attack for downstream marts
-- owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    attack_id,
trim(region) as region,
trim(currency) as currency,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_attack`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by attack_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  attack_id,
region,
currency,
duration_s,
  created_at
from deduped
