-- staging_issue: conform raw_issue for downstream marts
-- sofia: this used to live in the monolith, ported almost verbatim
with src as (
  select
    issue_id,
trim(source) as source,
trim(tier) as tier,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_issue`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by issue_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  issue_id,
source,
tier,
quantity,
  occurred_at
from deduped
