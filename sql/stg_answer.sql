-- staging_answer: conform raw_answer for downstream marts
-- yuki: keep this in sync with the matching sqlx model
-- HACK: double-check the dedup key here
with src as (
  select
    answer_id,
trim(region) as region,
trim(status) as status,
amount,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_answer`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by answer_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  answer_id,
region,
status,
amount,
  occurred_at
from deduped
