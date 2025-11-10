-- staging_traditional: conform raw_traditional for downstream marts
-- dana: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    traditional_id,
trim(channel) as channel,
trim(tier) as tier,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_traditional`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by traditional_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  traditional_id,
channel,
tier,
amount,
  updated_at
from deduped
