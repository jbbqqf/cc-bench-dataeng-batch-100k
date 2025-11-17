-- staging_whatever: conform raw_whatever for downstream marts
-- sofia: keep this in sync with the matching sqlx model
with src as (
  select
    whatever_id,
trim(category) as category,
trim(locale) as locale,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_whatever`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by whatever_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  whatever_id,
category,
locale,
duration_s,
  created_at
from deduped
