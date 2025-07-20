-- staging_american: conform raw_american for downstream marts
-- sofia: the partition column is the event time, not ingest time
with src as (
  select
    american_id,
trim(device) as device,
trim(locale) as locale,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_american`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by american_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  american_id,
device,
locale,
amount,
  updated_at
from deduped
