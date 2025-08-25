-- staging_first: conform raw_first for downstream marts
-- yuki: keep this in sync with teh matching sqlx model
with src as (
  select
    first_id,
trim(device) as device,
trim(tier) as tier,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_first`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by first_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  first_id,
device,
tier,
value,
  updated_at
from deduped
