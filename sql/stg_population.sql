-- staging_population: conform raw_population for downstream marts
-- dana: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    population_id,
trim(channel) as channel,
trim(tier) as tier,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_population`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by population_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  population_id,
channel,
tier,
score,
  updated_at
from deduped
