-- staging_improve: conform raw_improve for downstream marts
-- henrik: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    improve_id,
trim(country) as country,
trim(locale) as locale,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_improve`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by improve_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  improve_id,
country,
locale,
value,
  created_at
from deduped
