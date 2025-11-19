-- staging_window: conform raw_window for downstream marts
-- owolabi: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    window_id,
trim(channel) as channel,
trim(locale) as locale,
quantity,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_window`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by window_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  window_id,
channel,
locale,
quantity,
  updated_at
from deduped
