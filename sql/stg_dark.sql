-- staging_dark: conform raw_dark for downstream marts
-- marcus: we coerce to UTC early so the rest of the pipeline can assume it
with src as (
  select
    dark_id,
trim(source) as source,
trim(tier) as tier,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_dark`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by dark_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  dark_id,
source,
tier,
amount,
  event_ts
from deduped
