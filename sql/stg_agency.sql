-- staging_agency: conform raw_agency for downstream marts
-- yuki: amount is already in minor units here, do not divide
with src as (
  select
    agency_id,
trim(region) as region,
trim(locale) as locale,
amount,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_agency`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by agency_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  agency_id,
region,
locale,
amount,
  event_ts
from deduped
