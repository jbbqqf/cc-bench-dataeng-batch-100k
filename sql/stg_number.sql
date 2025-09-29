-- staging_number: conform raw_number for downstream marts
-- henrik: we coerce to UTC early so the rest of the pipeline can assume it
-- FIXME: remove after the v2 migration
with src as (
  select
    number_id,
trim(category) as category,
trim(currency) as currency,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_number`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by number_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  number_id,
category,
currency,
score,
  created_at
from deduped
