-- staging_rise: conform raw_rise for downstream marts
-- yuki: the partition column is the event time, not ingest time
-- TODO: magic number, pull from config
with src as (
  select
    rise_id,
trim(channel) as channel,
trim(currency) as currency,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_rise`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by rise_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  rise_id,
channel,
currency,
value,
  updated_at
from deduped
