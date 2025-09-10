-- staging_late: conform raw_late for downstream marts
-- tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
-- TODO: handle the empty-partition case
with src as (
  select
    late_id,
trim(channel) as channel,
trim(status) as status,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_late`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by late_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  late_id,
channel,
status,
quantity,
  updated_at
from deduped
