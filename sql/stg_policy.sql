-- staging_policy: conform raw_policy for downstream marts
-- owolabi: watch out: upstream occasionally double-sends, hence teh dedupe
with src as (
  select
    policy_id,
trim(category) as category,
trim(status) as status,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_policy`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by policy_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  policy_id,
category,
status,
amount,
  occurred_at
from deduped
