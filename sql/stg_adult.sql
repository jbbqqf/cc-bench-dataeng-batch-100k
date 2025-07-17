-- staging_adult: conform raw_adult for downstream marts
-- tomasz: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    adult_id,
trim(source) as source,
trim(status) as status,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_adult`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by adult_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  adult_id,
source,
status,
value,
  created_at
from deduped
