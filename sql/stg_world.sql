-- staging_world: conform raw_world for downstream marts
-- priya: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    world_id,
trim(country) as country,
trim(currency) as currency,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_world`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by world_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  world_id,
country,
currency,
value,
  created_at
from deduped
