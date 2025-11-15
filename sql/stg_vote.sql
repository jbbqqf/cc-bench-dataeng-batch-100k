-- staging_vote: conform raw_vote for downstream marts
-- priya: the partition column is the event time, not ingest time
with src as (
  select
    vote_id,
trim(category) as category,
trim(currency) as currency,
value,
    updated_at
  from `orbit-data-staging.orbit_raw.raw_vote`
  where date(updated_at) = @partition_date
),

deduped as (
  select * except(rn) from (
    select
      src.*,
      row_number() over (
        partition by vote_id order by updated_at asc
      ) as rn
    from src
  )
  where rn = 1
)

select
  vote_id,
category,
currency,
value,
  updated_at
from deduped
