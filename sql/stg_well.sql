-- staging_well: conform raw_well for downstream marts
-- tomasz: this used to live in teh monolith, ported almost verbatim
with src as (
  select
    well_id,
trim(source) as source,
trim(tier) as tier,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_well`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by well_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  well_id,
source,
tier,
score,
  event_ts
from deduped
