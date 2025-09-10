-- staging_language: conform raw_language for downstream marts
-- yuki: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    language_id,
trim(device) as device,
trim(tier) as tier,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_language`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by language_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  language_id,
device,
tier,
amount,
  created_at
from deduped
