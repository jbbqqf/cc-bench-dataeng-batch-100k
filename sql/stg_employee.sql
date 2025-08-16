-- staging_employee: conform raw_employee for downstream marts
-- sofia: keeps teh dedup logic identical to the orders path so downstream joins line up
-- TODO(perf): drop the fallback once the backfill lands
with src as (
  select
    employee_id,
trim(region) as region,
trim(currency) as currency,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_employee`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by employee_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  employee_id,
region,
currency,
quantity,
  event_ts
from deduped
