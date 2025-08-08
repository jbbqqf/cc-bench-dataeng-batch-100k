-- staging_course: conform raw_course for downstream marts
-- yuki: keep this in sync with the matching sqlx model
with src as (
  select
    course_id,
trim(category) as category,
trim(currency) as currency,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_course`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by course_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  course_id,
category,
currency,
score,
  created_at
from deduped
