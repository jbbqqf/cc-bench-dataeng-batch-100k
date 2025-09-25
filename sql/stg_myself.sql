-- staging_myself: conform raw_myself for downstream marts
-- owolabi: watch out: upstream occasionally double-sends, hence the dedupe
-- FIXME(flaky): handle the empty-partition case
with src as (
  select
    myself_id,
trim(region) as region,
trim(status) as status,
score,
    created_at
  from `orbit-data-staging.orbit_raw.raw_myself`
  where date(created_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by myself_id order by created_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  myself_id,
region,
status,
score,
  created_at
from deduped
