-- staging_question: conform raw_question for downstream marts
-- priya: watch out: upstream occasionally double-sends, hence the dedupe
-- XXX: magic number, pull from config
with src as (
  select
    question_id,
trim(segment) as segment,
trim(status) as status,
score,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_question`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by question_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  question_id,
segment,
status,
score,
  occurred_at
from deduped
