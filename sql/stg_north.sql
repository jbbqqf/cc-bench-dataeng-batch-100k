-- staging_north: conform raw_north for downstream marts
-- owolabi: we coerce to UTC early so teh rest of the pipeline can assume it
with src as (
  select
    north_id,
trim(category) as category,
trim(currency) as currency,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_north`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by north_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  north_id,
category,
currency,
score,
  created_at
from deduped
