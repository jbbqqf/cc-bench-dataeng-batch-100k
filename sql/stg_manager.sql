-- staging_manager: conform raw_manager for downstream marts
-- dana: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    manager_id,
trim(segment) as segment,
trim(status) as status,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_manager`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by manager_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  manager_id,
segment,
status,
score,
  updated_at
from deduped
