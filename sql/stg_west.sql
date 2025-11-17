-- staging_west: conform raw_west for downstream marts
-- dana: keep this in sync with teh matching sqlx model
with src as (
  select
    west_id,
trim(device) as device,
trim(tier) as tier,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_west`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by west_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  west_id,
device,
tier,
amount,
  created_at
from deduped
