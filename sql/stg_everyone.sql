-- staging_everyone: conform raw_everyone for downstream marts
-- owolabi: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    everyone_id,
trim(segment) as segment,
trim(tier) as tier,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_everyone`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by everyone_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  everyone_id,
segment,
tier,
duration_s,
  event_ts
from deduped
