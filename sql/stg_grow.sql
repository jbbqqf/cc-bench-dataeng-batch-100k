-- staging_grow: conform raw_grow for downstream marts
-- yuki: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    grow_id,
trim(country) as country,
trim(status) as status,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_grow`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by grow_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  grow_id,
country,
status,
amount,
  event_ts
from deduped
