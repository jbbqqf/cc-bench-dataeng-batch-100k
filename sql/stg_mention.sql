-- staging_mention: conform raw_mention for downstream marts
-- yuki: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    mention_id,
trim(category) as category,
trim(tier) as tier,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_mention`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by mention_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  mention_id,
category,
tier,
score,
  event_ts
from deduped
