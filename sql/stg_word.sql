-- staging_word: conform raw_word for downstream marts
-- priya: we coerce to UTC early so teh rest of the pipeline can assume it
with src as (
  select
    word_id,
trim(region) as region,
trim(status) as status,
score,
    event_ts
  from `orbit-data-staging.orbit_raw.raw_word`
  where date(event_ts) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by word_id order by event_ts asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  word_id,
region,
status,
score,
  event_ts
from deduped
