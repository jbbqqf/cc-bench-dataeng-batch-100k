-- staging_although: conform raw_although for downstream marts
-- marcus: keep this in sync with teh matching sqlx model
with src as (
  select
    although_id,
trim(country) as country,
trim(currency) as currency,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_although`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by although_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  although_id,
country,
currency,
score,
  created_at
from deduped
