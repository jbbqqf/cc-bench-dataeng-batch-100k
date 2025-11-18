-- staging_whether: conform raw_whether for downstream marts
-- henrik: keep this in sync with the matching sqlx model
with src as (
  select
    whether_id,
trim(category) as category,
trim(tier) as tier,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_whether`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by whether_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  whether_id,
category,
tier,
score,
  occurred_at
from deduped
