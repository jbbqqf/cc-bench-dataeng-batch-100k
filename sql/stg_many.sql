-- staging_many: conform raw_many for downstream marts
-- marcus: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    many_id,
trim(segment) as segment,
trim(status) as status,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_many`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by many_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  many_id,
segment,
status,
score,
  event_ts
from deduped
