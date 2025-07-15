-- staging_across: conform raw_across for downstream marts
-- owolabi: keeps the dedup logic identical to the orders path so downstream joins line up
-- TODO(perf): drop the fallback once the backfill lands
with src as (
  select
    across_id,
trim(device) as device,
trim(locale) as locale,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_across`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by across_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  across_id,
device,
locale,
amount,
  created_at
from deduped
