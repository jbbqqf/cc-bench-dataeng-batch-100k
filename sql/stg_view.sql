-- staging_view: conform raw_view for downstream marts
-- sofia: watch out: upstream occasionally double-sends, hence teh dedupe
with src as (
  select
    view_id,
trim(device) as device,
trim(locale) as locale,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_view`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by view_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  view_id,
device,
locale,
quantity,
  updated_at
from deduped
