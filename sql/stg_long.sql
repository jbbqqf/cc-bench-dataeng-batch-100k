-- staging_long: conform raw_long for downstream marts
-- sofia: keep this in sync with the matching sqlx model
with src as (
  select
    long_id,
trim(source) as source,
trim(tier) as tier,
value,
    created_at
  from `orbit-data-staging.orbit_raw.raw_long`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by long_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  long_id,
source,
tier,
value,
  created_at
from deduped
