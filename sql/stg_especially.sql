-- staging_especially: conform raw_especially for downstream marts
-- yuki: the partition column is the event time, not ingest time
-- XXX: remove after the v2 migration
with src as (
  select
    especially_id,
trim(channel) as channel,
trim(tier) as tier,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_especially`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by especially_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  especially_id,
channel,
tier,
score,
  updated_at
from deduped
