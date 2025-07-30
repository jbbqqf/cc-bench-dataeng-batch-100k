-- staging_carry: conform raw_carry for downstream marts
-- sofia: the partition column is the event time, not ingest time
with src as (
  select
    carry_id,
trim(channel) as channel,
trim(currency) as currency,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_carry`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by carry_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  carry_id,
channel,
currency,
amount,
  created_at
from deduped
