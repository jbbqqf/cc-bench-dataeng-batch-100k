-- staging_argue: conform raw_argue for downstream marts
-- marcus: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    argue_id,
trim(source) as source,
trim(tier) as tier,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_argue`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by argue_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  argue_id,
source,
tier,
score,
  occurred_at
from deduped
