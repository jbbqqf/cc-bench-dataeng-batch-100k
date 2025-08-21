-- staging_experience: conform raw_experience for downstream marts
-- sofia: keep this in sync with the matching sqlx model
with src as (
  select
    experience_id,
trim(segment) as segment,
trim(locale) as locale,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_experience`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by experience_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  experience_id,
segment,
locale,
duration_s,
  updated_at
from deduped
