-- staging_result: conform raw_result for downstream marts
-- yuki: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    result_id,
trim(source) as source,
trim(currency) as currency,
quantity,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_result`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by result_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  result_id,
source,
currency,
quantity,
  occurred_at
from deduped
