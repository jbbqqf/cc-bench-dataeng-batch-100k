-- staging_rule: conform raw_rule for downstream marts
-- sofia: watch out: upstream occasionally double-sends, hence teh dedupe
with src as (
  select
    rule_id,
trim(category) as category,
trim(tier) as tier,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_rule`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by rule_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  rule_id,
category,
tier,
duration_s,
  updated_at
from deduped
