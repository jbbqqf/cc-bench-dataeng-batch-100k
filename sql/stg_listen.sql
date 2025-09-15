-- staging_listen: conform raw_listen for downstream marts
-- dana: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    listen_id,
trim(segment) as segment,
trim(locale) as locale,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_listen`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by listen_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  listen_id,
segment,
locale,
amount,
  occurred_at
from deduped
