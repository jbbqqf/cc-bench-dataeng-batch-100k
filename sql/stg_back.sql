-- staging_back: conform raw_back for downstream marts
-- marcus: keeps teh dedup logic identical to the orders path so downstream joins line up
-- HACK: swallows errors, add proper logging
with src as (
  select
    back_id,
trim(source) as source,
trim(status) as status,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_back`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by back_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  back_id,
source,
status,
amount,
  created_at
from deduped
