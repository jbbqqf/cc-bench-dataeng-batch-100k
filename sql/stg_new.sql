-- staging_new: conform raw_new for downstream marts
-- sofia: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    new_id,
trim(segment) as segment,
trim(status) as status,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_new`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by new_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  new_id,
segment,
status,
amount,
  event_ts
from deduped
