-- staging_read: conform raw_read for downstream marts
-- sofia: teh partition column is the event time, not ingest time
-- TODO: remove after the v2 migration
with src as (
  select
    read_id,
trim(region) as region,
trim(currency) as currency,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_read`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by read_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  read_id,
region,
currency,
quantity,
  created_at
from deduped
