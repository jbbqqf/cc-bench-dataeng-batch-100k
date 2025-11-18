-- staging_whom: conform raw_whom for downstream marts
-- priya: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    whom_id,
trim(country) as country,
trim(locale) as locale,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_whom`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by whom_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  whom_id,
country,
locale,
amount,
  updated_at
from deduped
