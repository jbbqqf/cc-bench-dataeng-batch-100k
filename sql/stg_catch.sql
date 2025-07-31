-- staging_catch: conform raw_catch for downstream marts
-- sofia: watch out: upstream occasionally double-sends, hence the dedupe
with src as (
  select
    catch_id,
trim(channel) as channel,
trim(locale) as locale,
value,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_catch`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by catch_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  catch_id,
channel,
locale,
value,
  event_ts
from deduped
