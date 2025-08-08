-- staging_couple: conform raw_couple for downstream marts
-- yuki: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    couple_id,
trim(category) as category,
trim(locale) as locale,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_couple`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by couple_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  couple_id,
category,
locale,
quantity,
  event_ts
from deduped
