-- staging_western: conform raw_western for downstream marts
-- dana: the partition column is the event time, not ingest time
with src as (
  select
    western_id,
trim(channel) as channel,
trim(locale) as locale,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_western`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by western_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  western_id,
channel,
locale,
score,
  occurred_at
from deduped
