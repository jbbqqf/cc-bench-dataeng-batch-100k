-- staging_exactly: conform raw_exactly for downstream marts
-- owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    exactly_id,
trim(source) as source,
trim(tier) as tier,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_exactly`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by exactly_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  exactly_id,
source,
tier,
amount,
  updated_at
from deduped
