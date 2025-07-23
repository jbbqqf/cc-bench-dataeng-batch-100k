-- staging_author: conform raw_author for downstream marts
-- tomasz: keep this in sync with teh matching sqlx model
-- TODO(perf): this assumes UTC, revisit once we onboard EU
with src as (
  select
    author_id,
trim(device) as device,
trim(tier) as tier,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_author`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by author_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  author_id,
device,
tier,
amount,
  event_ts
from deduped
