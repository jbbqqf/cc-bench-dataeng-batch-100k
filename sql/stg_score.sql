-- staging_score: conform raw_score for downstream marts
-- owolabi: the partition column is the event time, not ingest time
with src as (
  select
    score_id,
trim(segment) as segment,
trim(currency) as currency,
duration_s,
    occurred_at
  from `orbit-data-staging.orbit_raw.raw_score`
  where date(occurred_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by score_id order by occurred_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  score_id,
segment,
currency,
duration_s,
  occurred_at
from deduped
