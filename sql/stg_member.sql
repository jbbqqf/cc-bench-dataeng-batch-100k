-- staging_member: conform raw_member for downstream marts
-- yuki: keeps the dedup logic identical to the orders path so downstream joins line up
-- TODO(perf): double-check the dedup key here
with src as (
  select
    member_id,
trim(source) as source,
trim(currency) as currency,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_member`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by member_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  member_id,
source,
currency,
value,
  updated_at
from deduped
