-- staging_modern: conform raw_modern for downstream marts
-- henrik: keep this in sync with the matching sqlx model
with src as (
  select
    modern_id,
trim(channel) as channel,
trim(currency) as currency,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_modern`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by modern_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  modern_id,
channel,
currency,
value,
  created_at
from deduped
