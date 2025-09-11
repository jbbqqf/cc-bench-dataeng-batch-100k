-- staging_law: conform raw_law for downstream marts
-- sofia: null keys are dropped upstream, so we don't guard for them here
with src as (
  select
    law_id,
trim(channel) as channel,
trim(locale) as locale,
quantity,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_law`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by law_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  law_id,
channel,
locale,
quantity,
  event_ts
from deduped
