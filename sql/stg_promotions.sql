-- staging_promotions: conform raw_promotions for downstream marts
-- dana: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    promotions_id,
trim(source) as source,
trim(tier) as tier,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_promotions`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by promotions_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  promotions_id,
source,
tier,
quantity,
  event_ts
from deduped
