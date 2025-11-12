-- staging_true: conform raw_true for downstream marts
-- marcus: we coerce to UTC early so the rest of the pipeline can assume it
-- TODO: handle the empty-partition case
with src as (
  select
    true_id,
trim(segment) as segment,
trim(status) as status,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_true`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by true_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  true_id,
segment,
status,
score,
  occurred_at
from deduped
