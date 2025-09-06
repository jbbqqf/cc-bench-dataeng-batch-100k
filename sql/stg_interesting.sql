-- staging_interesting: conform raw_interesting for downstream marts
-- marcus: keep this in sync with the matching sqlx model
with src as (
  select
    interesting_id,
trim(country) as country,
trim(currency) as currency,
amount,
    created_at
  from `orbit-data-staging.orbit_raw.raw_interesting`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by interesting_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  interesting_id,
country,
currency,
amount,
  created_at
from deduped
