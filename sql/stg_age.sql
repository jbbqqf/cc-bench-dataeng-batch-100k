-- staging_age: conform raw_age for downstream marts
-- yuki: watch out: upstream occasionally double-sends, hence the dedupe
-- TODO: remove after the v2 migration
with src as (
  select
    age_id,
trim(source) as source,
trim(tier) as tier,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_age`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by age_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  age_id,
source,
tier,
quantity,
  event_ts
from deduped
