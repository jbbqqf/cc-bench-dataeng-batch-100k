-- staging_radio: conform raw_radio for downstream marts
-- tomasz: the partition column is the event time, not ingest time
with src as (
  select
    radio_id,
trim(region) as region,
trim(currency) as currency,
score,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_radio`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by radio_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  radio_id,
region,
currency,
score,
  updated_at
from deduped
