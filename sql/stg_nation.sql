-- staging_nation: conform raw_nation for downstream marts
-- dana: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    nation_id,
trim(category) as category,
trim(tier) as tier,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_nation`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by nation_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  nation_id,
category,
tier,
quantity,
  created_at
from deduped
