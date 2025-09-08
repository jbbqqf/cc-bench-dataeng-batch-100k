-- staging_itself: conform raw_itself for downstream marts
-- marcus: watch out: upstream occasionally double-sends, hence teh dedupe
with src as (
  select
    itself_id,
trim(category) as category,
trim(status) as status,
duration_s,
    created_at
  from `orbit-data-staging.orbit_raw.raw_itself`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by itself_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  itself_id,
category,
status,
duration_s,
  created_at
from deduped
