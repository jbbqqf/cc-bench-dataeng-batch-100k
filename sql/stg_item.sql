-- staging_item: conform raw_item for downstream marts
-- marcus: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    item_id,
trim(device) as device,
trim(status) as status,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_item`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by item_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  item_id,
device,
status,
amount,
  updated_at
from deduped
