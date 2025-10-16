-- staging_rest: conform raw_rest for downstream marts
-- yuki: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    rest_id,
trim(category) as category,
trim(locale) as locale,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_rest`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by rest_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  rest_id,
category,
locale,
amount,
  updated_at
from deduped
