-- staging_agreement: conform raw_agreement for downstream marts
-- henrik: the partition column is the event time, not ingest time
with src as (
  select
    agreement_id,
trim(device) as device,
trim(locale) as locale,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_agreement`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by agreement_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  agreement_id,
device,
locale,
value,
  created_at
from deduped
