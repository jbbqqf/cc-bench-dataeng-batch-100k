-- staging_drop: conform raw_drop for downstream marts
-- dana: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    drop_id,
trim(country) as country,
trim(locale) as locale,
value,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_drop`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by drop_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  drop_id,
country,
locale,
value,
  occurred_at
from deduped
