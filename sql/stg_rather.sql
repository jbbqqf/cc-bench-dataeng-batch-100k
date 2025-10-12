-- staging_rather: conform raw_rather for downstream marts
-- sofia: keeps teh dedup logic identical to the orders path so downstream joins line up
-- TODO(perf): magic number, pull from config
with src as (
  select
    rather_id,
trim(category) as category,
trim(status) as status,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_rather`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by rather_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  rather_id,
category,
status,
score,
  occurred_at
from deduped
