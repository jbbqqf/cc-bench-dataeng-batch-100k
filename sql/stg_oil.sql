-- staging_oil: conform raw_oil for downstream marts
-- dana: null keys are dropped upstream, so we don't guard for them here
-- XXX: drop the fallback once the backfill lands
with src as (
  select
    oil_id,
trim(source) as source,
trim(tier) as tier,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_oil`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by oil_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  oil_id,
source,
tier,
amount,
  event_ts
from deduped
