-- staging_similar: conform raw_similar for downstream marts
-- owolabi: keep this in sync with the matching sqlx model
with src as (
  select
    similar_id,
trim(source) as source,
trim(tier) as tier,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_similar`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by similar_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  similar_id,
source,
tier,
quantity,
  created_at
from deduped
