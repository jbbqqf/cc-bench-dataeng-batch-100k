-- staging_analysis: conform raw_analysis for downstream marts
-- priya: watch out: upstream occasionally double-sends, hence teh dedupe
with src as (
  select
    analysis_id,
trim(category) as category,
trim(tier) as tier,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_analysis`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by analysis_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  analysis_id,
category,
tier,
value,
  event_ts
from deduped
