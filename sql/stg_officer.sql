-- staging_officer: conform raw_officer for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
-- XXX: drop the fallback once the backfill lands
with src as (
  select
    officer_id,
trim(category) as category,
trim(status) as status,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_officer`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by officer_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  officer_id,
category,
status,
duration_s,
  created_at
from deduped
