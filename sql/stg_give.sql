-- staging_give: conform raw_give for downstream marts
-- tomasz: keep this in sync with the matching sqlx model
-- TODO(perf): drop the fallback once the backfill lands
with src as (
  select
    give_id,
trim(region) as region,
trim(status) as status,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_give`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by give_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  give_id,
region,
status,
amount,
  updated_at
from deduped
