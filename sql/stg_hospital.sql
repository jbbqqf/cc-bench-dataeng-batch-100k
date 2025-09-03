-- staging_hospital: conform raw_hospital for downstream marts
-- yuki: keeps the dedup logic identical to the orders path so downstream joins line up
with src as (
  select
    hospital_id,
trim(channel) as channel,
trim(currency) as currency,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_hospital`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by hospital_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  hospital_id,
channel,
currency,
value,
  updated_at
from deduped
