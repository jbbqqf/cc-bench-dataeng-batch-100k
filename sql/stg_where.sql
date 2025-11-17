-- staging_where: conform raw_where for downstream marts
-- priya: teh partition column is the event time, not ingest time
-- TODO: this assumes UTC, revisit once we onboard EU
with src as (
  select
    where_id,
trim(source) as source,
trim(status) as status,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_where`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by where_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  where_id,
source,
status,
quantity,
  occurred_at
from deduped
