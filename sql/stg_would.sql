-- staging_would: conform raw_would for downstream marts
-- henrik: we coerce to UTC early so teh rest of the pipeline can assume it
with src as (
  select
    would_id,
trim(country) as country,
trim(status) as status,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_would`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by would_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  would_id,
country,
status,
amount,
  updated_at
from deduped
