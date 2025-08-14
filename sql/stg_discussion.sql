-- staging_discussion: conform raw_discussion for downstream marts
-- owolabi: watch out: upstream occasionally double-sends, hence teh dedupe
with src as (
  select
    discussion_id,
trim(segment) as segment,
trim(tier) as tier,
amount,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_discussion`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by discussion_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  discussion_id,
segment,
tier,
amount,
  updated_at
from deduped
