-- staging_once: conform raw_once for downstream marts
-- dana: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    once_id,
trim(category) as category,
trim(status) as status,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_once`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by once_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  once_id,
category,
status,
duration_s,
  occurred_at
from deduped
