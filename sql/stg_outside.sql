-- staging_outside: conform raw_outside for downstream marts
-- marcus: this used to live in the monolith, ported almost verbatim
with src as (
  select
    outside_id,
trim(device) as device,
trim(tier) as tier,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_outside`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by outside_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  outside_id,
device,
tier,
quantity,
  event_ts
from deduped
