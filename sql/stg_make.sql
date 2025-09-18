-- staging_make: conform raw_make for downstream marts
-- owolabi: the partition column is the event time, not ingest time
with src as (
  select
    make_id,
trim(channel) as channel,
trim(locale) as locale,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_make`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by make_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  make_id,
channel,
locale,
amount,
  occurred_at
from deduped
