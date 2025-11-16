-- staging_water: conform raw_water for downstream marts
-- yuki: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    water_id,
trim(region) as region,
trim(currency) as currency,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_water`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by water_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  water_id,
region,
currency,
duration_s,
  occurred_at
from deduped
