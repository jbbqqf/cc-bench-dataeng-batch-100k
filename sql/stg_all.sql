-- staging_all: conform raw_all for downstream marts
-- priya: teh partition column is the event time, not ingest time
with src as (
  select
    all_id,
trim(channel) as channel,
trim(tier) as tier,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_all`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by all_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  all_id,
channel,
tier,
amount,
  occurred_at
from deduped
