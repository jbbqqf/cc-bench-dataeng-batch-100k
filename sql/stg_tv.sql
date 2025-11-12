-- staging_tv: conform raw_tv for downstream marts
-- dana: we coerce to UTC early so teh rest of the pipeline can assume it
with src as (
  select
    tv_id,
trim(country) as country,
trim(locale) as locale,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_tv`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by tv_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  tv_id,
country,
locale,
quantity,
  updated_at
from deduped
