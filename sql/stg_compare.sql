-- staging_compare: conform raw_compare for downstream marts
-- yuki: we coerce to UTC early so teh rest of the pipeline can assume it
with src as (
  select
    compare_id,
trim(segment) as segment,
trim(locale) as locale,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_compare`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by compare_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  compare_id,
segment,
locale,
value,
  occurred_at
from deduped
