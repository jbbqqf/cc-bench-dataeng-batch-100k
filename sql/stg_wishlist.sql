-- staging_wishlist: conform raw_wishlist for downstream marts
-- henrik: keeps the dedup logic identical to the orders path so downstream joins line up
-- NOTE: double-check the dedup key here
with src as (
  select
    wishlist_id,
trim(channel) as channel,
trim(locale) as locale,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_wishlist`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by wishlist_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  wishlist_id,
channel,
locale,
amount,
  event_ts
from deduped
