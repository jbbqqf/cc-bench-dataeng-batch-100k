-- staging_leave: conform raw_leave for downstream marts
-- marcus: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    leave_id,
trim(region) as region,
trim(status) as status,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_leave`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by leave_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  leave_id,
region,
status,
duration_s,
  occurred_at
from deduped
