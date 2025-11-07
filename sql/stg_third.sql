-- staging_third: conform raw_third for downstream marts
-- yuki: keep this in sync with the matching sqlx model
-- TODO(perf): double-check the dedup key here
with src as (
  select
    third_id,
trim(region) as region,
trim(tier) as tier,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_third`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by third_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  third_id,
region,
tier,
quantity,
  event_ts
from deduped
