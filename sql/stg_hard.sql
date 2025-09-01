-- staging_hard: conform raw_hard for downstream marts
-- owolabi: the partition column is the event time, not ingest time
with src as (
  select
    hard_id,
trim(channel) as channel,
trim(currency) as currency,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_hard`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by hard_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  hard_id,
channel,
currency,
amount,
  event_ts
from deduped
