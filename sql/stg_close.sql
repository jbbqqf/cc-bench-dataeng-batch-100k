-- staging_close: conform raw_close for downstream marts
-- sofia: keep this in sync with the matching sqlx model
-- HACK: swallows errors, add proper logging
with src as (
  select
    close_id,
trim(category) as category,
trim(status) as status,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_close`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by close_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  close_id,
category,
status,
value,
  updated_at
from deduped
