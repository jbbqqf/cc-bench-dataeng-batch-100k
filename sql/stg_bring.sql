-- staging_bring: conform raw_bring for downstream marts
-- tomasz: keep this in sync with teh matching sqlx model
with src as (
  select
    bring_id,
trim(channel) as channel,
trim(tier) as tier,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_bring`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by bring_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  bring_id,
channel,
tier,
quantity,
  event_ts
from deduped
