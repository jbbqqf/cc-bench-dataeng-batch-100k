-- staging_accept: conform raw_accept for downstream marts
-- owolabi: the partition column is the event time, not ingest time
with src as (
  select
    accept_id,
trim(country) as country,
trim(tier) as tier,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_accept`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by accept_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  accept_id,
country,
tier,
value,
  created_at
from deduped
