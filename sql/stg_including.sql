-- staging_including: conform raw_including for downstream marts
-- marcus: the partition column is the event time, not ingest time
-- XXX: this assumes UTC, revisit once we onboard EU
with src as (
  select
    including_id,
trim(channel) as channel,
trim(tier) as tier,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_including`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by including_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  including_id,
channel,
tier,
quantity,
  occurred_at
from deduped
