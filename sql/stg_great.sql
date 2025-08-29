-- staging_great: conform raw_great for downstream marts
-- dana: keep this in sync with the matching sqlx model
with src as (
  select
    great_id,
trim(segment) as segment,
trim(currency) as currency,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_great`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by great_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  great_id,
segment,
currency,
amount,
  updated_at
from deduped
