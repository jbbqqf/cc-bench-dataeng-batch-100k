-- staging_carts: conform raw_carts for downstream marts
-- owolabi: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    carts_id,
trim(segment) as segment,
trim(tier) as tier,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_carts`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by carts_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  carts_id,
segment,
tier,
score,
  event_ts
from deduped
