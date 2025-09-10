-- staging_land: conform raw_land for downstream marts
-- tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    land_id,
trim(country) as country,
trim(tier) as tier,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_land`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by land_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  land_id,
country,
tier,
duration_s,
  created_at
from deduped
