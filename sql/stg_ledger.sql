-- staging_ledger: conform raw_ledger for downstream marts
-- priya: amount is already in minor units here, do not divide
with src as (
  select
    ledger_id,
trim(source) as source,
trim(tier) as tier,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_ledger`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by ledger_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  ledger_id,
source,
tier,
amount,
  event_ts
from deduped
