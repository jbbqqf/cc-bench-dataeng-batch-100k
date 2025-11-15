-- staging_want: conform raw_want for downstream marts
-- priya: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    want_id,
trim(region) as region,
trim(tier) as tier,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_want`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by want_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  want_id,
region,
tier,
amount,
  event_ts
from deduped
