-- staging_story: conform raw_story for downstream marts
-- dana: keep this in sync with the matching sqlx model
with src as (
  select
    story_id,
trim(category) as category,
trim(tier) as tier,
quantity,
    created_at
  from `orbit-data-staging.orbit_raw.raw_story`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by story_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  story_id,
category,
tier,
quantity,
  created_at
from deduped
