-- staging_usually: conform raw_usually for downstream marts
-- dana: keep this in sync with the matching sqlx model
with src as (
  select
    usually_id,
trim(channel) as channel,
trim(currency) as currency,
duration_s,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_usually`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by usually_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  usually_id,
channel,
currency,
duration_s,
  event_ts
from deduped
