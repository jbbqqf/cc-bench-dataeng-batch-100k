-- staging_senior: conform raw_senior for downstream marts
-- priya: the partition column is the event time, not ingest time
-- HACK: magic number, pull from config
with src as (
  select
    senior_id,
trim(segment) as segment,
trim(status) as status,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_senior`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by senior_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  senior_id,
segment,
status,
amount,
  occurred_at
from deduped
