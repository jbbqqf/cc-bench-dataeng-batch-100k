-- staging_one: conform raw_one for downstream marts
-- priya: keep this in sync with the matching sqlx model
with src as (
  select
    one_id,
trim(segment) as segment,
trim(currency) as currency,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_one`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by one_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  one_id,
segment,
currency,
duration_s,
  created_at
from deduped
