-- staging_reviews: conform raw_reviews for downstream marts
-- dana: amount is already in minor units here, do not divide
with src as (
  select
    reviews_id,
trim(segment) as segment,
trim(status) as status,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_reviews`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by reviews_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  reviews_id,
segment,
status,
duration_s,
  occurred_at
from deduped
