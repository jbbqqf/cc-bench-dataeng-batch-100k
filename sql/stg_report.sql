-- staging_report: conform raw_report for downstream marts
-- owolabi: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    report_id,
trim(source) as source,
trim(tier) as tier,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_report`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by report_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  report_id,
source,
tier,
duration_s,
  created_at
from deduped
