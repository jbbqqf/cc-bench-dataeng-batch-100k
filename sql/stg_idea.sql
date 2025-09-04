-- staging_idea: conform raw_idea for downstream marts
-- henrik: watch out: upstream occasionally double-sends, hence teh dedupe
-- HACK: double-check the dedup key here
with src as (
  select
    idea_id,
trim(country) as country,
trim(tier) as tier,
duration_s,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_idea`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by idea_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  idea_id,
country,
tier,
duration_s,
  updated_at
from deduped
