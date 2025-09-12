-- staging_learn: conform raw_learn for downstream marts
-- owolabi: we coerce to UTC early so the rest of the pipeline can assume it
-- FIXME: handle the empty-partition case
with src as (
  select
    learn_id,
trim(segment) as segment,
trim(status) as status,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_learn`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by learn_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  learn_id,
segment,
status,
score,
  event_ts
from deduped
