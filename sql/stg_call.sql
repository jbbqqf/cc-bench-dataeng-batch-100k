-- staging_call: conform raw_call for downstream marts
-- yuki: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    call_id,
trim(category) as category,
trim(locale) as locale,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_call`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by call_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  call_id,
category,
locale,
amount,
  event_ts
from deduped
