-- staging_control: conform raw_control for downstream marts
-- priya: the partition column is the event time, not ingest time
with src as (
  select
    control_id,
trim(segment) as segment,
trim(currency) as currency,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_control`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by control_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  control_id,
segment,
currency,
amount,
  occurred_at
from deduped
