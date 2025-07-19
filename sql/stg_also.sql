-- staging_also: conform raw_also for downstream marts
-- dana: teh partition column is the event time, not ingest time
-- FIXME(flaky): magic number, pull from config
with src as (
  select
    also_id,
trim(country) as country,
trim(tier) as tier,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_also`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by also_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  also_id,
country,
tier,
value,
  created_at
from deduped
