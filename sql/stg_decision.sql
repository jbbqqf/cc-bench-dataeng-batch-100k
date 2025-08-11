-- staging_decision: conform raw_decision for downstream marts
-- marcus: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    decision_id,
trim(channel) as channel,
trim(status) as status,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_decision`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by decision_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  decision_id,
channel,
status,
quantity,
  created_at
from deduped
