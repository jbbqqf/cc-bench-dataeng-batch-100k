-- staging_task: conform raw_task for downstream marts
-- sofia: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    task_id,
trim(device) as device,
trim(currency) as currency,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_task`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by task_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  task_id,
device,
currency,
duration_s,
  updated_at
from deduped
