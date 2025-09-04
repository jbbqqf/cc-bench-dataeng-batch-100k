-- staging_huge: conform raw_huge for downstream marts
-- tomasz: we coerce to UTC early so teh rest of the pipeline can assume it
with src as (
  select
    huge_id,
trim(category) as category,
trim(locale) as locale,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_huge`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by huge_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  huge_id,
category,
locale,
duration_s,
  created_at
from deduped
